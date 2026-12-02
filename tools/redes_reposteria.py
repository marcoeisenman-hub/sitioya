# Genera el post "Ejemplo de la semana: Repostería" (1080x1350) para @sitioya.pty.
# Toma una captura real (celular) de la página de ejemplo redes/semana/reposteria/ con
# playwright-core (tools/reels/node_modules) y la mete en un celular, con el mismo estilo
# que el carrusel de la heladería.
# Uso: python3 tools/redes_reposteria.py  -> redes/ejemplo-reposteria/*.png
import os
import subprocess
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from redes_heladeria import (CORAL, CORAL_D, CREMA, NAVY, SOFT, BLANCO, LINEA, celular, fuente,  # noqa: E402
                             logo_sitioya, parrafo, pastilla, sombra, texto_ancho)

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(RAIZ, 'redes', 'ejemplo-reposteria')
PAGINA = os.path.join(RAIZ, 'redes', 'semana', 'reposteria', 'index.html')
os.makedirs(SALIDA, exist_ok=True)

# Colores de la página de ejemplo (Miga & Malva)
R_CIRUELA = '#3A1F3D'; R_MALVA = '#EEDDF3'; R_ROSA = '#F4B9C4'; R_VERDE = '#E5F0DA'

CAPTURA = r"""
const {chromium}=require(process.argv[1]+'/tools/reels/node_modules/playwright-core');
(async()=>{
  const fs=require('fs');
  const fijo=process.env.HOME+'/Library/Caches/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-mac-arm64/chrome-headless-shell';
  const ruta=process.env.PW_CHROME||(fs.existsSync(fijo)?fijo:undefined); // si no, Playwright busca su Chromium
  const b=await chromium.launch(ruta?{executablePath:ruta}:{});
  const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
  await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});
  await p.addStyleTag({content:'*,*::before,*::after{animation-play-state:paused!important}'});
  await p.waitForTimeout(400);
  await p.screenshot({path:process.argv[3]});
  await b.close();
})();
"""


def capturar():
    ruta = os.path.join(SALIDA, 'captura-celular.png')
    # La animación de entrada dura ~2 s: se espera a que termine antes de pausar
    script = CAPTURA.replace("waitUntil:'networkidle'});", "waitUntil:'networkidle'});await p.waitForTimeout(2600);", 1)
    subprocess.run(['node', '-e', script, RAIZ, PAGINA, ruta], check=True)
    return Image.open(ruta).convert('RGBA')


def post(pantalla):
    W, H = 1080, 1350
    im = Image.new('RGBA', (W, H), CREMA)
    d = ImageDraw.Draw(im)
    d.ellipse((540, 420, 1300, 1180), fill=R_MALVA)
    d.ellipse((-170, 1000, 230, 1400), fill=R_VERDE)
    pastilla(d, (70, 80), 'EJEMPLO DE LA SEMANA', fuente(30, 900), CORAL, NAVY, pad=(30, 16))
    d.text((66, 170), 'Repostería', font=fuente(150, 900), fill=NAVY)
    parrafo(d, (72, 348), 'Así podría quedar la página de tu negocio.', fuente(46, 700), SOFT, 940, 1.25)

    y = 540
    for t in ('Menú con precios', 'Galería de fotos', 'Horario a la vista', 'Pedidos por WhatsApp'):
        d.rounded_rectangle((72, y, 92, y + 20), 6, fill=R_ROSA)
        d.text((112, y - 14), t, font=fuente(36, 700), fill=NAVY)
        y += 68

    # Tarjeta con el link para verla en vivo
    caja = (66, 850, 556, 1040)
    sombra(im, caja, 28, desp=(0, 14), difuso=24, alfa=40)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(caja, 28, fill=BLANCO)
    d.text((96, 878), 'Mírala en vivo', font=fuente(30, 800), fill=CORAL_D)
    d.text((96, 926), 'sitioya.vercel.app', font=fuente(34, 800), fill=NAVY)
    d.text((96, 972), '/redes/semana/reposteria', font=fuente(28, 600), fill=SOFT)

    celular(im, (600, 450), pantalla, ancho=390, alto=760, girar=-4)
    d = ImageDraw.Draw(im)
    d.text((72, 1100), 'Negocio, precios y datos de ejemplo', font=fuente(24, 500), fill=SOFT)

    # Pie: logo + usuario
    logo_sitioya(im, (70, H - 120), 58)
    d = ImageDraw.Draw(im)
    f = fuente(28, 700)
    t = '@sitioya.pty'
    d.text((W - 70 - texto_ancho(d, t, f), H - 106), t, font=f, fill=SOFT)
    return im


def main():
    pantalla = capturar()
    im = post(pantalla)
    nombre = os.path.join(SALIDA, 'reposteria-post.png')
    im.convert('RGB').save(nombre, optimize=True)
    print(nombre, im.size)


if __name__ == '__main__':
    main()
