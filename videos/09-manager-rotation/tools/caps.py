import sys
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1]
def pill(text, font_path, size, out, bg=(16,16,20,190), fg=(255,255,255,255), wght=None):
    f = ImageFont.truetype(font_path, size)
    if wght:
        try: f.set_variation_by_axes([14, wght])
        except Exception: pass
    W, H = 1080, 1920
    img = Image.new("RGBA", (W, H), (0,0,0,0)); dr = ImageDraw.Draw(img)
    l,t,r,b = dr.textbbox((0,0), text, font=f)
    pw, ph = (r-l)+80, (b-t)+48
    x0 = (W-pw)//2; y0 = 185
    dr.rounded_rectangle([x0, y0, x0+pw, y0+ph], radius=ph//2, fill=bg)
    dr.text((x0+40-l, y0+24-t), text, font=f, fill=fg)
    img.save(out)
pill("context window", f"{d}/font/Inter.ttf", 72, f"{d}/cap-window.png", wght=700)
pill("context rot", f"{d}/font/Inter.ttf", 72, f"{d}/cap-rot.png", wght=700)
pill("START HERE", f"{d}/font/PermanentMarker-Regular.ttf", 84, f"{d}/cap-start.png", bg=(255,214,64,235), fg=(20,20,20,255))
