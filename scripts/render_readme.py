#!/usr/bin/env python3
"""Generate documentation-only visuals. Requires Pillow and NumPy, never at runtime.

Uses explicit 3D coordinates with an orthographic camera, projected solids and
surface-constrained marks rather than a live WebGL renderer. The motion depicts
form layout changes, not measured execution time or a Word rendering preview.
"""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/readme'
OUT.mkdir(parents=True,exist_ok=True)
FONTS=Path('/usr/share/fonts/truetype/artifacts')
def font(size,kind='regular'):
    paths={'regular':FONTS/'inter/Inter_400Regular.ttf','bold':FONTS/'space-grotesk/SpaceGrotesk_700Bold.ttf','mono':FONTS/'dm-mono/DMMono_400Regular.ttf'}
    fallback={'regular':'DejaVuSans.ttf','bold':'DejaVuSans-Bold.ttf','mono':'DejaVuSansMono.ttf'}
    try:return ImageFont.truetype(str(paths[kind]),size)
    except OSError:return ImageFont.truetype(fallback[kind],size)
def rr(d,xy,r,fill,outline=None,width=1):d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=width)
def label(d,xy,s,sz=13,color='#8aa2b5',kind='mono'):d.text(xy,s,font=font(sz,kind),fill=color)
def smooth(t):return max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def mix(a,b,t):return tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def base(w,h):
    yy,xx=np.mgrid[0:h,0:w]
    r=np.sqrt(((xx-w*.76)/(w*.65))**2+((yy-h*.44)/(h*.85))**2)
    g=np.clip(1-r,0,1)**2
    a=np.stack([8+9*g,15+20*g,28+34*g],axis=-1).astype('uint8')
    im=Image.fromarray(a,'RGB');d=ImageDraw.Draw(im)
    # A quiet technical grid confined to the right half.
    for x in range(445,w-18,28):
        for y in range(24,h-15,28):d.point((x,y),fill='#253847')
    rr(d,(1,1,w-2,h-2),17,None,'#30475d',1)
    return im
W,H=920,320
BG=base(W,H)
def hero(t):
    im=BG.copy();d=ImageDraw.Draw(im)
    # Exact textual hierarchy is stationary; animation is limited to the model.
    rr(d,(35,30,74,69),10,'#113448','#77e8ed')
    for j in range(3):d.line([(45,41+j*8),(64,41+j*8)],fill='#80fbf3',width=2)
    label(d,(85,38),'WORD LAYOUT ENGINE',13,'#91b8cc')
    label(d,(35,85),'WordFit',72,'#eff9ff','bold')
    label(d,(39,170),'Forms that adapt.',26,'#a2fff1','bold')
    label(d,(40,214),'EDITABLE DOCX  /  OFFLINE',14,'#b9cfdb')
    # Small factual chips, not a fake dashboard.
    rr(d,(39,259,177,292),7,'#122839','#2b5161')
    label(d,(51,267),'40.2 KiB',15,'#e1fcff','bold')
    rr(d,(187,259,331,292),7,'#122839','#2b5161')
    label(d,(199,267),'0 runtime deps',13,'#a7e8e1')
    # 3D world: x runs across page, y along page, z rises above the platen.
    theta=-0.16+0.15*math.sin(t*2*math.pi*.75)
    c,s=math.cos(theta),math.sin(theta)
    cx,cy=681,162
    def proj(v):
        x,y,z=v
        u=c*x-s*y;v=s*x+c*y
        return (cx+u*.89-v*.54,cy+u*.38+v*.45-z)
    def poly(points,fill,edge=None,width=1):
        pts=[proj(p) for p in points];d.polygon(pts,fill=fill)
        if edge:d.line(pts+[pts[0]],fill=edge,width=width,joint='curve')
    def line(a,b,color,width=1):d.line([proj(a),proj(b)],fill=color,width=width)
    def rect(x,y,w,h,z,fill,edge=None,width=1):
        poly([(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z)],fill,edge,width)
    def slab(x,y,w,h,z,thick,top,edge,side1,side2):
        poly([(x+w,y,z-thick),(x+w,y+h,z-thick),(x+w,y+h,z),(x+w,y,z)],side1,edge)
        poly([(x,y+h,z-thick),(x+w,y+h,z-thick),(x+w,y+h,z),(x,y+h,z)],side2,edge)
        rect(x,y,w,h,z,top,edge)
    # Draw system platform, ring-like wireframe around it, and angular registration marks.
    for radius in [100,137,174]:
        pts=[proj((radius*math.cos(i*math.pi/64),radius*math.sin(i*math.pi/64),-65)) for i in range(129)]
        d.line(pts,fill='#233c55',width=1)
    for x in [-155,155]:
        for y in [-120,120]:
            line((x,y,-65),(x*.83,y,-65),'#5e929e',1)
            line((x,y,-65),(x,y*.80,-65),'#5e929e',1)
    slab(-116,-92,232,184,-55,10,'#162d47','#355c73','#102337','#113e4a')
    rect(-104,-80,208,160,-54,'#0d1f32','#3b677c')
    # Floating form pages, each visibly a solid layer.
    f=smooth((t-.20)/.55)
    h=150+31*f; z=8+8*math.sin(t*math.pi); x=-88; y=-h/2
    slab(x+9,y+8,176,h,z-34,5,'#204363','#3d8091','#15354c','#103040')
    slab(x+4,y+5,176,h,z-19,5,'#294d69','#4cb7be','#17445a','#0e3943')
    slab(x,y,176,h,z,7,'#d8e9ee','#88dbe1','#7c9da8','#9bc5cb')
    # Page header, stable label column, four rows; row height changes without column drift.
    rect(x+13,y+13,58,7,z+.4,'#21405b')
    rect(x+13,y+25,99,3,z+.4,'#809ba6')
    table_y=y+40
    heights=[23,23+31*f,23,23]
    ty=table_y
    ink='#55737e';outline='#557983'
    for i,rh in enumerate(heights):
        rect(x+13,ty,48,rh,z+.5,'#bcd5de',outline)
        rect(x+61,ty,102,rh,z+.5,'#edf8f8',outline)
        rect(x+19,ty+7,29-(i%2)*5,3,z+.7,'#567684')
        if i==1:
            # Longer text becomes legible on additional lines as the row expands.
            col=mix((173,119,88),(24,134,132),f)
            for j in range(1+int(2.99*f)):
                rect(x+69,ty+6+j*8,82-j*11,3,z+1,col)
            if f<.43:
                line((x+153,ty+5,z+1),(x+153,ty+rh-5,z+1),'#bc7550',2)
        else:
            rect(x+69,ty+7,34+i*7,4,z+.7,'#70a3ac')
        ty+=rh
    # Scan plane crosses the page once and reveals expansion. No flickering.
    scan=smooth((t-.03)/.75)
    if .04<t<.88:
        yy=y+scan*h; col='#6cf9e9'
        line((x-12,yy,z+2),(x+188,yy,z+2),'#2d948f',5)
        line((x-12,yy,z+3),(x+188,yy,z+3),col,2)
        for sx in (x-12,x+188):
            line((sx,yy,z+2),(sx,yy,z+19),col,1)
    # A legible external annotation, anchored to the vertical feature.
    status='FIXED HEIGHT' if t<.30 else ('ROWS EXPANDING' if t<.74 else 'FLEXIBLE LAYOUT')
    accent='#e5b18d' if t<.30 else '#81eee3'
    rr(d,(698,275,897,301),6,'#10283a','#365a6d')
    label(d,(709,281),status,12,accent)
    return im

# A second visual trades perspective for precision: direct fixed vs flexible rows.
DW,DH=920,248
def compare(t):
    im=base(DW,DH);d=ImageDraw.Draw(im)
    label(d,(31,17),'BEFORE',14,'#f3c5a2')
    label(d,(31,42),'Fixed-height form',23,'#f7fcff','bold')
    label(d,(488,17),'AFTER',14,'#8ffaea')
    label(d,(488,42),'Expandable form',23,'#f7fcff','bold')
    # same table columns, adaptive row depth on right
    f=smooth((t-.1)/.7)
    def table(x,adaptive):
        y=88;ct=150; total=390
        h=34+round(32*f) if adaptive else 34
        rows=[('Name',34),('Address',h),('Reference',34)]
        for i,(name,height) in enumerate(rows):
            d.rectangle((x,y,x+ct,y+height),fill='#172b3e',outline='#47637a')
            d.rectangle((x+ct,y,x+total,y+height),fill='#101e2d',outline='#47637a')
            label(d,(x+11,y+8),name,13,'#d9e7ed','regular')
            if i==1:
                s='12 Orchard Lane, Suite 400'
                label(d,(x+ct+10,y+7),s,13,'#dceff2','regular')
                if adaptive:
                    if f>.18:label(d,(x+ct+10,y+26),'North District, 440021',13,'#dceff2','regular')
                    if f>.78:label(d,(x+ct+10,y+45),'Building A',13,'#dceff2','regular')
                else:
                    d.line([(x+ct+4,y+height-2),(x+total-4,y+height-2)],fill='#f1a87d',width=2)
            else:label(d,(x+ct+10,y+8),'[Fill]',13,'#78d9d2','regular')
            y+=height
        return y
    table(31,False);table(488,True)
    # arrow is conceptual flow, not a timing chart
    d.line([(433,129),(474,129)],fill='#6eebdf',width=2)
    d.polygon([(473,123),(482,129),(473,135)],fill='#6eebdf')
    label(d,(31,200),'Clips additional lines',13,'#f2c3a4','regular')
    label(d,(488,226),'Row grows; columns remain stable',13,'#96efe4','regular')
    return im
def encode(make,stem,n=42):
    # First and final frames are held; no indefinite loop (GIF default: play once).
    frames=[make(i/(n-1)) for i in range(n)]
    frames[-1].save(OUT/f'{stem}.png',optimize=True)
    # Shared optimized palette keeps colors stable across frames and reduces size.
    thumb=Image.new('RGB',(frames[0].width,frames[0].height*4))
    for i,v in enumerate([0,n//3,2*n//3,n-1]):thumb.paste(frames[v],(0,i*frames[0].height))
    palette=thumb.quantize(colors=96,method=Image.Quantize.MEDIANCUT)
    frames=[x.quantize(palette=palette,dither=Image.Dither.NONE) for x in frames]
    durations=[95]*n;durations[0]=450;durations[-1]=1300
    frames[0].save(OUT/f'{stem}.gif',save_all=True,append_images=frames[1:],duration=durations,optimize=True,disposal=1)
    for ext in ('gif','png'):print(stem,ext,(OUT/f'{stem}.{ext}').stat().st_size)
if __name__=='__main__':
    encode(hero,'wordfit-motion',44)
    encode(compare,'form-reflow',32)
