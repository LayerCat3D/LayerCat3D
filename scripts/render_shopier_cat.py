# Regenerate the header asset with Pillow: python scripts/render_shopier_cat.py images/dekor
from PIL import Image, ImageDraw
from pathlib import Path
from math import sin,cos,pi
import sys
OUT=Path(sys.argv[1]); W,H,S=170,102,3
ink='#2b2035'; dark='#45344e'; lilac='#ac77b5'; pink='#e79aaa'
def sprite(t):
 im=Image.new('RGBA',(128*S,106*S));d=ImageDraw.Draw(im)
 def bounds(a): return tuple(round(z*S) for z in a)
 def pts(a):return [(round(x*S),round(y*S)) for x,y in a]
 def oval(a,f,o=None,w=1):d.ellipse(bounds(a),fill=f,outline=o,width=round(w*S))
 def line(a,f,w=1):d.line(pts(a),fill=f,width=round(w*S),joint='curve')
 def poly(a,f):d.polygon(pts(a),fill=f)
 def arc(a,start,end,f,w=1):d.arc(bounds(a),start,end,fill=f,width=round(w*S))
 def rect(a,r,f,o=None,w=1):d.rounded_rectangle(bounds(a),radius=round(r*S),fill=f,outline=o,width=round(w*S))
 # Familiar charcoal cat with plum headband from the original animation.
 tail=[(86,72),(101,72),(112,65),(117,53),(116,47)]
 line(tail,ink,12);line(tail,dark,7);oval((112.5,43,119.5,50),dark)
 oval((36,44,94,86),dark,ink,2)
 oval((49,56,81,82),'#57405e')
 oval((47,64,83,81),lilac,ink,1.25)
 # Make the action legible at favicon size: strong tray/cookie contrast.
 rect((15,75,109,100),10,'#edd9e9','#a36eab',1.6)
 rect((19,78,105,96),7,'#fdf2ec','#d3a6c7',1)
 for x,y,a in [(31,87,6),(94,87,6)]:
  oval((x-a,y-a,x+a,y+a),'#ebb17b','#a96a4c',1)
  for u,v in [(-2,0),(1,-2),(2,2)]:oval((x+u-.8,y+v-.8,x+u+.8,y+v+.8),'#71404b')
 a=sin(t*2*pi*1.65); phase=(1+a)/2
 oval((52-phase*2,83,76+phase*2,96),'#ffc78c','#b77855',1.25)
 for x,y in [(57,89),(62,93),(66,88),(71,92),(73,87)]:oval((x-1.25,y-1.25,x+1.25,y+1.25),'#74464e')
 # Alternating paw presses; the moving tips visibly touch the cookie.
 for k in range(2):
  q=(1+sin(t*2*pi*1.65+k*pi))/2
  x=(51+5*q) if k==0 else (79-5*q); y=74+17*q
  joint=(40,58) if k==0 else (87,58)
  line([joint,((joint[0]+x)/2,y-10),(x,y)],ink,12)
  line([joint,((joint[0]+x)/2,y-10),(x,y)],dark,8)
  oval((x-6,y-3,x+6,y+4),dark,ink,1)
  for j in (-2.4,0,2.4):oval((x+j-.8,y+1,x+j+.8,y+2.4),'#c98eb2')
 bob=1.35*sin(t*2*pi*1.65+1)
 def at(y):return y+bob
 poly([(31,at(29)),(28,at(5)),(49,at(18)),(75,at(17)),(92,at(4)),(99,at(32))],ink)
 poly([(33,at(13)),(45,at(20)),(35,at(23))],lilac)
 poly([(88,at(12)),(91,at(23)),(80,at(20))],lilac)
 oval((29,at(16),99,at(65)),ink)
 oval((32,at(19),96,at(62)),dark)
 rect((35,at(18),94,at(28)),4,lilac,ink,1)
 oval((87,at(18),95,at(27)),'#e3accc')
 if sin(t*2*pi*.51)>.93:
  arc((44,at(33),53,at(41)),194,346,'#fff1e6',1.65)
  arc((73,at(33),82,at(41)),194,346,'#fff1e6',1.65)
 else:
  for x in (49,78):
   oval((x-2.7,at(34),x+2.7,at(41)),ink)
   oval((x-1.5,at(34.4),x+.5,at(37.1)),'#fff6ed')
 for x in (41,86):
  oval((x-4.6,at(43),x+4.6,at(47)),pink)
 poly([(61,at(44)),(66,at(44)),(63.5,at(47))],'#f4b6c5')
 arc((58,at(44),64,at(51)),2,149,'#f0b3d0',1)
 arc((63,at(44),69,at(51)),26,174,'#f0b3d0',1)
 line([(31,at(44)),(24,at(42))],ink,1)
 line([(95,at(44)),(102,at(42))],ink,1)
 for x,y,shift in [(16,54,0),(110,22,.35),(108,38,.61)]:
  r=max(0,3.6*sin((t*.87+shift)*2*pi))
  if r>1.1:
   poly([(x,y-r),(x+r*.28,y-r*.28),(x+r,y),(x+r*.28,y+r*.28),(x,y+r),(x-r*.28,y+r*.28),(x-r,y),(x-r*.28,y-r*.28)],'#dc975d')
 return im
def ease(a):return a*a*(3-2*a)
def frame(t,show=False):
 im=Image.new('RGBA',(W*S,H*S))
 if not show and (t<.64 or t>=5.58):return im.resize((W,H))
 if show or 1.52<=t<4.54:p=1.
 elif t<1.52:p=ease((t-.64)/.88)
 else:p=1-ease((t-4.54)/1.04)
 dx=104*(1-p);dy=dx
 source=sprite(t)
 if p<1:
  source=source.rotate(-44*(1-p),Image.Resampling.BICUBIC,expand=True)
 # Retreat diagonally behind the button; visible body settles upright.
 x=round((21+dx)*S)-(source.width-128*S)//2
 y=round((-1+dy)*S)-(source.height-106*S)//2
 im.alpha_composite(source,(x,y))
 return im.resize((W,H),Image.Resampling.LANCZOS)
still=frame(2.31,True);still.save(OUT/'shopier-kurabiye-kedisi.png',optimize=True)
frames=[frame(i*.08) for i in range(79)]
# A shared palette prevents the plum and cookie colours from flickering.
palette=Image.new('RGB',(W,H*9),'white')
for i,k in enumerate([10,13,17,22,28,34,41,52,63]):
 a=frames[k];palette.paste(a,(0,i*H),a)
pal=palette.quantize(colors=127,method=Image.Quantize.MEDIANCUT)
encoded=[]
for a in frames:
 rgb=Image.new('RGB',a.size,'#fffdfc');rgb.paste(a,mask=a.getchannel('A'))
 p=rgb.quantize(palette=pal,dither=Image.Dither.NONE)
 alpha=a.getchannel('A').point(lambda v: 255 if v<126 else 0)
 # Index 255 is reserved for transparency, regardless of Pillow palette padding.
 p=p.point([0 if n>=127 else n for n in range(256)])
 p.paste(255,mask=alpha);p.info['transparency']=255
 encoded.append(p)
encoded[0].save(OUT/'shopier-kurabiye-kedisi.gif',save_all=True,append_images=encoded[1:],duration=80,loop=0,transparency=255,disposal=2,optimize=False)
