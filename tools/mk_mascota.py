"""arte/mascota.png (fondo transparente) -> src/js/00-mascota.js. Uso, desde tools/: python3 mk_mascota.py"""
import base64, io
from PIL import Image
im = Image.open('../arte/mascota.png').convert('RGBA'); im = im.crop(im.getchannel('A').getbbox())
H = 310; W = H * im.width / im.height; x = (320 - W) / 2  # tamaño dentro del cuadro de 320
im = im.resize((round(W * 1.6), round(H * 1.6)), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'WEBP', quality=86, method=6)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 320" class="dv dvimg"><ellipse cx="160" cy="314" rx="92" ry="5" fill="#0003" class="dv-sh"/>'
       f'<g class="dv-b"><image href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}" x="{x:.1f}" y="4" width="{W:.1f}" height="{H}"/></g></svg>')
open('../src/js/00-mascota.js', 'w').write("/* Mascota: se genera con tools/mk_mascota.py desde arte/mascota.png; no se edita a mano. */\n\nconst DVSVG =\n  '" + svg + "';\n")
print(len(b.getvalue()) // 1024, 'KB', im.size)
