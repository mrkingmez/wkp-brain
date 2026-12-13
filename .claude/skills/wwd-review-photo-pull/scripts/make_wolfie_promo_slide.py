import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, r"D:\WKP\.claude\skills\wwd-review-photo-pull\scripts")
import make_wolfie_winner_kit as k
k.TROPHY_RENDER = r"D:/Blender Projects/Frozen Wolfie Trophy v1 Renders/FrozenWolfie_Trophy_ThreeQuarter_Transparent.png"
OUT = r"L:\Winter Wolfs Den review show\Frost-Cast\Award Show 2026\Social Nominees"
SC = r"D:\WKP\scratch\promo"
L1, L2, L3, DATE = "THE 2ND ANNUAL", "WINTER WOLF'S DEN", "AWARDS", "30 DECEMBER 2026"
k.check_text(L1, L2, L3, DATE)

def ferns(size):
    fr = Image.new("RGBA", size, (0,0,0,0)); d = ImageDraw.Draw(fr)
    sx, sy = size[0]/k.W, size[1]/k.H
    for o,x0,y0,x1,y1,w in k.FERNS:
        d.line((x0*sx,y0*sy,x1*sx,y1*sy), fill=k.ICE+(34+22*w,), width=w)
    return fr

def shadow_text(d, xy, s, f, fill, anchor):
    d.text((xy[0]+3, xy[1]+4), s, font=f, fill=(0,8,20,200), anchor=anchor)
    d.text(xy, s, font=f, fill=fill, anchor=anchor)

def spot(size, cx, cy, rx, ry, a):
    yy,xx = np.mgrid[0:size[1],0:size[0]]
    g = np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))
    im = Image.new("RGBA", size, (150,225,255,0)); im.putalpha(Image.fromarray((g*a).astype(np.uint8))); return im

def build(size, ratio):
    W,H = size
    bg = k.stage_bg(k.STAGE_CLEAN, W, H, text_right=(1000 if ratio=="16x9" else 0))
    if ratio=="16x9":
        box=(1010,70,1830,1020); cx=1420; cy=560
    else:
        box=(150,470,930,1230); cx=540; cy=840
    bg.alpha_composite(spot(size,cx,cy,W*0.30,H*0.36,150))
    fr = ferns(size)
    # keep frost out of the type
    m = Image.new("L", size, 0); d0 = ImageDraw.Draw(m)
    if ratio=="16x9": d0.rectangle((60,150,1000,900), fill=255)
    else: d0.rectangle((40,60,1040,470), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(40))
    fr.putalpha(Image.fromarray((np.array(fr.getchannel("A"))*(1-np.array(m)/255*0.9)).astype(np.uint8)))
    bg.alpha_composite(fr)
    bg.alpha_composite(k.trophy_layer(size, box))
    t = Image.new("RGBA", size, (0,0,0,0)); d = ImageDraw.Draw(t)
    if ratio=="16x9":
        x=110
        shadow_text(d,(x,330),L1,k.fnt(k.SANS,64),k.CYAN+(255,),"ls")
        f2,_=k.fit(L2,k.SANS,118,840,1)
        shadow_text(d,(x,455),L2,f2,k.WHITE+(255,),"ls")
        f3=k.fnt(k.SANS,170)
        shadow_text(d,(x,625),L3,f3,k.WHITE+(255,),"ls")
        d.line((x,690,x+420,690),fill=k.CYAN+(200,),width=4)
        shadow_text(d,(x,775),DATE,k.fnt(k.SANS,80),k.ICE+(255,),"ls")
    else:
        c=540
        shadow_text(d,(c,150),L1,k.fnt(k.SANS,54),k.CYAN+(255,),"ms")
        f2,_=k.fit(L2,k.SANS,100,900,1)
        shadow_text(d,(c,255),L2,f2,k.WHITE+(255,),"ms")
        shadow_text(d,(c,400),L3,k.fnt(k.SANS,140),k.WHITE+(255,),"ms")
        d.line((c-210,300,c+210,300),fill=k.CYAN+(0,),width=1)
        d.line((c-230,440,c+230,440),fill=k.CYAN+(200,),width=3)
        shadow_text(d,(c,1285),DATE,k.fnt(k.SANS,68),k.ICE+(255,),"ms")
    bg.alpha_composite(t)
    return bg

for size,r in (((1920,1080),"16x9"),((1080,1350),"4x5")):
    im = build(size,r)
    im.save(os.path.join(SC,f"promo_{r}_rgba.png"))
    im.convert("RGB").save(os.path.join(SC,f"promo_{r}_preview.png"))
    print(r,"ok")
