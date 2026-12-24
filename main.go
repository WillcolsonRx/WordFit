// WordFit native loader. The embedded HTML performs all document processing
// in a browser; no documents are read, uploaded, or stored by this executable.
package main

import (
	"bytes"
	_ "embed"
	"flag"
	"fmt"
	"log"
	"net/http"
	"net/url"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strings"
	"time"
)

//go:embed WordFit_Offline.html
var app []byte

var version = "dev"

func publishHTML(dir string) (string, error) {
	if err := os.MkdirAll(dir, 0700); err != nil { return "", err }
	// Unique per-run HTML avoids replacing an existing user's file.
	f, err := os.CreateTemp(dir, "WordFit-*.html")
	if err != nil { return "", err }
	name := f.Name()
	if _, err := f.Write(app); err != nil {
		f.Close(); os.Remove(name); return "", err
	}
	if err := f.Close(); err != nil { os.Remove(name); return "", err }
	return name, nil
}

func fileURL(filename string) string {
	p := filepath.ToSlash(filename)
	if runtime.GOOS == "windows" && !strings.HasPrefix(p, "/") { p = "/" + p }
	return (&url.URL{Scheme:"file", Path:p}).String()
}

func launch(filename string) error {
	u := fileURL(filename)
	switch runtime.GOOS {
	case "windows":
		return exec.Command("rundll32.exe", "url.dll,FileProtocolHandler", u).Run()
	case "darwin":
		return exec.Command("/usr/bin/open", u).Run()
	default:
		if exe, err := exec.LookPath("xdg-open"); err == nil {
			return exec.Command(exe, u).Run()
		}
		if exe, err := exec.LookPath("gio"); err == nil {
			return exec.Command(exe, "open", u).Run()
		}
		return fmt.Errorf("no default browser opener found")
	}
}

func handler(w http.ResponseWriter,r *http.Request) {
	if r.URL.Path != "/" && r.URL.Path != "/index.html" {
		http.NotFound(w,r);return
	}
	if r.Method != http.MethodGet && r.Method != http.MethodHead {
		w.Header().Set("Allow","GET, HEAD")
		http.Error(w,"Method not allowed",http.StatusMethodNotAllowed);return
	}
	w.Header().Set("Content-Type","text/html; charset=utf-8")
	w.Header().Set("X-Content-Type-Options","nosniff")
	w.Header().Set("Referrer-Policy","no-referrer")
	w.Header().Set("Cache-Control","no-store")
	w.Header().Set("Content-Security-Policy","default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; connect-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
	http.ServeContent(w,r,"index.html",time.Time{},bytes.NewReader(app))
}

func main() {
	ver:=flag.Bool("version",false,"print version")
	check:=flag.Bool("self-test",false,"verify embedded application, without opening browser")
	serve:=flag.String("serve","","serve HTML on explicit address (example: 127.0.0.1:8080)")
	extract:=flag.String("extract","","write the offline app into the specified directory")
	flag.Parse()
	if *ver {fmt.Println("WordFit "+version);return}
	if *check {
		if !bytes.Contains(app,[]byte("function optimize(")) || !bytes.Contains(app,[]byte("</html>")) {log.Fatal("embedded app incomplete")}
		fmt.Printf("WordFit %s: embedded app OK (%d bytes)\n",version,len(app));return
	}
	if *serve!="" {
		s:=&http.Server{Addr:*serve,Handler:http.HandlerFunc(handler),ReadHeaderTimeout:5*time.Second,ReadTimeout:10*time.Second,WriteTimeout:15*time.Second,IdleTimeout:30*time.Second,MaxHeaderBytes:16384}
		log.Printf("WordFit %s serving at %s (documents stay in browser)",version,*serve)
		log.Fatal(s.ListenAndServe())
	}
	dir:=*extract
	if dir=="" {
		base,err:=os.UserCacheDir()
		if err!=nil{log.Fatal(err)}
		dir=filepath.Join(base,"WordFit")
	}
	filename,err:=publishHTML(dir)
	if err!=nil{log.Fatal(err)}
	if *extract!=""{fmt.Println(filename);return}
	if err:=launch(filename);err!=nil {
		log.Fatalf("Could not open browser: %s. Open %s manually.",err,filename)
	}
}
