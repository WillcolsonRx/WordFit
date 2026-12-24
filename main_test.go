package main

import (
	"bytes"
	"net/http/httptest"
	"os"
	"strings"
	"testing"
)

func TestEmbeddedHTML(t *testing.T) {
	p,err:=publishHTML(t.TempDir());if err!=nil{t.Fatal(err)}
	data,err:=os.ReadFile(p);if err!=nil||!bytes.Equal(data,app){t.Fatal("embedded HTML differs",err)}
	if !strings.HasPrefix(fileURL(p),"file:"){t.Fatal("invalid file URI")}
}
func TestStaticHandler(t *testing.T) {
	for _, tc:=range []struct{ method,path string; status int }{
		{"GET","/",200},{"HEAD","/",200},{"POST","/",405},{"GET","/document",404},
	}{
		r:=httptest.NewRecorder();handler(r,httptest.NewRequest(tc.method,tc.path,nil))
		if r.Code!=tc.status{t.Errorf("%s %s: %d",tc.method,tc.path,r.Code)}
		if tc.method=="GET"&&tc.status==200&&!bytes.Equal(r.Body.Bytes(),app){t.Fatal("served HTML differs")}
		if tc.method=="POST"&&r.Header().Get("Allow")!="GET, HEAD"{t.Fatal("missing method restriction")}
	}
}
