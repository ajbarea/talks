import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
out, font = sys.argv[1], sys.argv[2]
W = 1024
img = Image.new("RGB", (W, W), (52, 46, 40))          # dark desk-wood backdrop
note = Image.new("RGBA", (760, 760), (255, 214, 64, 255))
d = ImageDraw.Draw(note)
d.rectangle([0, 0, 759, 70], fill=(240, 196, 48, 255))  # adhesive strip, slightly darker
f = ImageFont.truetype(font, 150)
for i, line in enumerate(["START", "HERE"]):
    w = d.textlength(line, font=f)
    d.text(((760 - w) / 2, 190 + i * 200), line, font=f, fill=(20, 20, 20, 255))
note = note.rotate(-4, resample=Image.BICUBIC, expand=True)
shadow = Image.new("RGBA", note.size, (0, 0, 0, 0))
shadow.paste((0, 0, 0, 120), mask=note.split()[3])
shadow = shadow.filter(ImageFilter.GaussianBlur(14))
x = (W - note.width) // 2; y = (W - note.height) // 2
img.paste(shadow, (x + 12, y + 18), shadow)
img.paste(note, (x, y), note)
img.save(out, quality=95)
