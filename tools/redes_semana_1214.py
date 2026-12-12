# Genera las artes de la semana del 14 al 18 de diciembre de 2026 para @sitioya.pty,
# con el mismo estilo de los posts de siempre (tools/redes_heladeria.py y tools/redes_posts.py).
#   lun 14: post "Lo que un cliente busca antes de escribirte" + story encuesta
#   mar 15: post antes/después de una página (el reel sale de tools/reels/hacer_reels.sh pagina-vieja)
#   mié 16: ejemplo de la semana: veterinaria (post + story con link + og.jpg de la página de ejemplo)
#   jue 17: precios claros (post + story)
#   vie 18: carrusel de preguntas frecuentes (6 slides) + story de preguntas
# Las capturas de celular salen de las páginas de verdad con playwright-core (tools/reels/node_modules).
# Uso: python3 tools/redes_semana_1214.py
#   -> redes/posts/13..16-*.png, redes/preguntas-frecuentes/*.png, redes/ejemplo-veterinaria/*.png + og.jpg
import os
import subprocess
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from redes_heladeria import (BLANCO, BLUSH, CORAL, CORAL_D, CREMA, LINEA, MENTA, NAVY, SOFT, base,  # noqa: E402
                             boton_cierre, caja_punteada, celular, envolver, fuente, kicker, logo_sitioya, parrafo,
                             pastilla, pie, sombra, texto_ancho)
from redes_posts import MENTA_CLARO, celular_chico, icono, pie_simple  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POSTS = os.path.join(RAIZ, 'redes', 'posts')
FAQ = os.path.join(RAIZ, 'redes', 'preguntas-frecuentes')
VET = os.path.join(RAIZ, 'redes', 'ejemplo-veterinaria')
for c in (POSTS, FAQ, VET):
    os.makedirs(c, exist_ok=True)

# Colores de la página de ejemplo (veterinaria Bigote & Cola)
V_TINTA = '#123B36'; V_MENTA = '#E3EFE9'; V_AMBAR = '#F4A340'; V_AMBAR_CLARO = '#FDECD3'

CAPTURA = r"""
const {chromium}=require(process.argv[1]+'/tools/reels/node_modules/playwright-core');
(async()=>{
  const fs=require('fs');
  const fijo=process.env.HOME+'/Library/Caches/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-mac-arm64/chrome-headless-shell';
  const ruta=process.env.PW_CHROME||(fs.existsSync(fijo)?fijo:undefined); // si no, Playwright busca su Chromium
  const b=await chromium.launch(ruta?{executablePath:ruta}:{});
  try{
    const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
    await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});
    await p.waitForTimeout(2600); // animaciones de entrada
    const y=+process.argv[4]||0;
    if(y){
      await p.evaluate(async y=>{for(let i=0;i<=y;i+=300){window.scrollTo({top:i,behavior:'instant'});await new Promise(r=>setTimeout(r,80));}window.scrollTo({top:y,behavior:'instant'});},y);
      await p.waitForTimeout(1600);
    }
    await p.addStyleTag({content:'*,*::before,*::after{animation-play-state:paused!important}'});
    await p.waitForTimeout(300);
    await p.screenshot({path:process.argv[3]});
  } finally { await b.close(); }
})();
"""


def capturar(pagina, salida, scroll=0):
    """Captura de celular (390x844 a 2x) de una página local."""
    subprocess.run(['node', '-e', CAPTURA, RAIZ, pagina, salida, str(scroll)], check=True)
    return Image.open(salida).convert('RGBA')


def guardar(im, carpeta, nombre, tam):
    assert im.size == tam, (nombre, im.size)
    ruta = os.path.join(carpeta, nombre)
    if nombre.endswith('.jpg'):
        im.convert('RGB').save(ruta, quality=88, optimize=True)
    else:
        im.convert('RGB').save(ruta, optimize=True)
    print(os.path.relpath(ruta, RAIZ), im.size)


def titulo(d, lineas, y, tam, x=66, salto=None, ancho_max=1014):
    f = fuente(tam, 900)
    salto = salto or int(tam * 1.08)
    for linea, color in lineas:
        assert x + texto_ancho(d, linea, f) < ancho_max, linea
        d.text((x, y), linea, font=f, fill=color)
        y += salto
    return y


def tarjetas_numeradas(im, items, y, fondo_num=BLUSH, color_num=CORAL_D):
    """Tarjetas blancas con número, título y descripción (como el post de 3 cosas que pierde tu negocio)."""
    d = ImageDraw.Draw(im)
    ft, fd = fuente(38, 900), fuente(27, 500)
    for n, (tit, desc) in enumerate(items, 1):
        ld = envolver(d, desc, fd, 730)
        alto = 26 + 48 + 4 + len(ld) * 36 + 24
        sombra(im, (70, y, 1010, y + alto), 34, desp=(0, 12), difuso=22, alfa=28)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((70, y, 1010, y + alto), 34, fill=BLANCO)
        cy = y + alto / 2
        d.ellipse((104, cy - 48, 200, cy + 48), fill=fondo_num)
        fnum = fuente(56, 900)
        s = str(n)
        d.text((152 - texto_ancho(d, s, fnum) / 2, cy - 36), s, font=fnum, fill=color_num)
        d.text((240, y + 26), tit, font=ft, fill=NAVY)
        ty = y + 26 + 48 + 4
        for linea in ld:
            d.text((240, ty), linea, font=fd, fill=SOFT); ty += 36
        y += alto + 18
    return y


# ---------- Lunes 14: lo que un cliente busca antes de escribirte ----------

BUSCA = [
    ('Qué vendes', 'Fotos de tus productos o de tu trabajo, para ver si es lo que necesita.'),
    ('Cuánto cuesta', 'Tus precios, o por lo menos desde cuánto.'),
    ('Dónde y cuándo', 'Tu ubicación y tu horario, sin tener que preguntar.'),
    ('Cómo pedirte', 'Un botón para escribirte o reservar con un toque.'),
]


def post_lo_que_busca():
    im = base(1080, 1350)
    d = ImageDraw.Draw(im)
    d.ellipse((660, -260, 1360, 440), fill=MENTA_CLARO)
    d.ellipse((-240, 1000, 280, 1520), fill=BLUSH)
    kicker(d, (70, 80), 'Antes de escribirte')
    y = titulo(d, (('Lo que un cliente', NAVY), ('busca antes de', NAVY), ('escribirte', CORAL)), 130, 84, salto=90)
    y = tarjetas_numeradas(im, BUSCA, y + 22)
    d = ImageDraw.Draw(im)
    fin = boton_cierre(d, y + 4, [('¿Tu negocio lo tiene ', False), ('a la vista', True), ('?', False)], tam=36)
    assert fin < 1205, fin
    pie_simple(im)
    return im


def story_encuesta_dm():
    im = base(1080, 1920)
    d = ImageDraw.Draw(im)
    d.ellipse((620, -220, 1380, 540), fill=MENTA_CLARO)
    d.ellipse((-300, 1500, 420, 2220), fill=BLUSH)
    logo_sitioya(im, (80, 250), 76)
    d = ImageDraw.Draw(im)
    titulo(d, (('¿Qué te', NAVY), ('preguntan más', NAVY), ('por DM?', CORAL)), 420, 112, x=76, salto=122)
    # espacio para el sticker de encuesta (Precio / Horario)
    caja_punteada(d, (110, 860, 970, 1180), 44, '#E9CDB4')
    y = parrafo(d, (80, 1250), 'Con una página, eso ya está a la vista.', fuente(52, 800), NAVY, 920, 1.2)
    y = parrafo(d, (80, y + 18), 'Síguenos en @sitioya.pty y mira ejemplos', fuente(40, 500), SOFT, 920, 1.3)
    # espacio para el sticker de mención
    caja_punteada(d, (300, y + 40, 780, y + 170), 40, '#E9CDB4')
    return im


# ---------- Martes 15: antes y después de una página ----------

def post_antes_despues_pagina(antes, despues):
    im = base(1080, 1350)
    d = ImageDraw.Draw(im)
    d.ellipse((600, 360, 1340, 1100), fill=MENTA_CLARO)
    d.ellipse((-260, 420, 420, 1100), fill='#F3E9DF')
    kicker(d, (70, 80), 'Misma barbería, otra página')
    titulo(d, (('Antes y', NAVY), ('después', CORAL)), 128, 104, salto=110)
    ancho = 330
    recorte = lambda p: p.crop((0, 0, p.width, int(p.width * 1.78)))  # noqa: E731  (que no quede tan alto)
    _, h1 = celular_chico(im, (110, 400), recorte(antes), ancho, girar=-3)
    _, h2 = celular_chico(im, (630, 384), recorte(despues), ancho, girar=3)
    d = ImageDraw.Draw(im)
    pastilla(d, (110 + ancho / 2 + 10, 372), 'ANTES', fuente(30, 900), NAVY, CREMA, pad=(26, 12), centro=True)
    pastilla(d, (630 + ancho / 2 + 10, 356), 'DESPUÉS', fuente(30, 900), MENTA, NAVY, pad=(26, 12), centro=True)
    y = max(400 + h1, 384 + h2) + 26
    assert y < 1110, y
    fi = fuente(29, 800)
    items = ('Se ve bien en el celular', 'Precios a la vista', 'Reserva por WhatsApp')
    x = 72
    for t in items:
        w = texto_ancho(d, t, fi) + 92
        if x + w > 1010:  # no cabe: otra fila
            x, y = 72, y + 76
        d.rounded_rectangle((x, y, x + w, y + 64), 32, fill=BLANCO)
        icono(d, x + 34, y + 32, True)
        d.text((x + 64, y + 14), t, font=fi, fill=NAVY)
        x += w + 12
    d.text((x + 14, y + 18), 'Negocio de ejemplo', font=fuente(24, 500), fill=SOFT)
    assert y + 64 < 1200, y
    pie_simple(im)
    return im


# ---------- Miércoles 16: ejemplo de la semana, veterinaria ----------

def post_veterinaria(pantalla):
    W, H = 1080, 1350
    im = Image.new('RGBA', (W, H), CREMA)
    d = ImageDraw.Draw(im)
    d.ellipse((540, 420, 1300, 1180), fill=V_MENTA)
    d.ellipse((-170, 1000, 230, 1400), fill=V_AMBAR_CLARO)
    pastilla(d, (70, 80), 'EJEMPLO DE LA SEMANA', fuente(30, 900), CORAL, NAVY, pad=(30, 16))
    f = fuente(150, 900)
    assert 66 + texto_ancho(d, 'Veterinaria', f) < 1030
    d.text((66, 170), 'Veterinaria', font=f, fill=NAVY)
    parrafo(d, (72, 348), 'Así podría quedar la página de tu negocio.', fuente(46, 700), SOFT, 940, 1.25)
    y = 540
    for t in ('Servicios con precios', 'Citas por WhatsApp', 'Horario a la vista', 'Preguntas respondidas'):
        d.rounded_rectangle((72, y, 92, y + 20), 6, fill=V_AMBAR)
        d.text((112, y - 14), t, font=fuente(36, 700), fill=NAVY)
        y += 68
    caja = (66, 850, 556, 1040)
    sombra(im, caja, 28, desp=(0, 14), difuso=24, alfa=40)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(caja, 28, fill=BLANCO)
    d.text((96, 878), 'Mírala en vivo', font=fuente(30, 800), fill=CORAL_D)
    d.text((96, 926), 'sitioya.vercel.app', font=fuente(34, 800), fill=NAVY)
    d.text((96, 972), '/redes/ejemplo-veterinaria', font=fuente(27, 600), fill=SOFT)
    celular(im, (600, 450), pantalla, ancho=390, alto=760, girar=-4)
    d = ImageDraw.Draw(im)
    d.text((72, 1100), 'Negocio, precios y datos de ejemplo', font=fuente(24, 500), fill=SOFT)
    logo_sitioya(im, (70, H - 120), 58)
    d = ImageDraw.Draw(im)
    f = fuente(28, 700)
    t = '@sitioya.pty'
    d.text((W - 70 - texto_ancho(d, t, f), H - 106), t, font=f, fill=SOFT)
    return im


def story_veterinaria(pantalla):
    im = base(1080, 1920)
    d = ImageDraw.Draw(im)
    d.ellipse((560, 520, 1400, 1360), fill=V_MENTA)
    d.ellipse((-300, 1560, 420, 2280), fill=V_AMBAR_CLARO)
    logo_sitioya(im, (80, 200), 70)
    d = ImageDraw.Draw(im)
    pastilla(d, (80, 330), 'EJEMPLO DE LA SEMANA', fuente(30, 900), CORAL, NAVY, pad=(30, 16))
    titulo(d, (('Veterinaria', NAVY),), 420, 132, x=76)
    parrafo(d, (82, 590), 'Agenda una cita de ejemplo y mira cómo te llega por WhatsApp.', fuente(42, 600), SOFT, 470, 1.3)
    celular(im, (560, 690), pantalla, ancho=430, alto=850, girar=4)
    d = ImageDraw.Draw(im)
    d.text((82, 920), 'Toca el link', font=fuente(44, 900), fill=CORAL_D)
    d.text((82, 976), 'y pruébala', font=fuente(44, 900), fill=NAVY)
    # espacio para el sticker de link
    caja_punteada(d, (76, 1080, 520, 1210), 40, '#E9CDB4')
    d.text((82, 1240), 'Negocio y datos de ejemplo', font=fuente(26, 500), fill=SOFT)
    # espacio para el sticker de mención
    caja_punteada(d, (300, 1640, 780, 1770), 40, '#E9CDB4')
    return im


def og_veterinaria(pantalla):
    W, H = 1200, 630
    im = Image.new('RGBA', (W, H), CREMA)
    d = ImageDraw.Draw(im)
    d.ellipse((700, 40, 1340, 680), fill=V_MENTA)
    pastilla(d, (64, 64), 'EJEMPLO DE LA SEMANA', fuente(26, 900), CORAL, NAVY, pad=(26, 14))
    d.text((60, 140), 'Veterinaria', font=fuente(110, 900), fill=NAVY)
    parrafo(d, (66, 286), 'Servicios con precios, citas por WhatsApp, horario y preguntas frecuentes.', fuente(32, 600),
            SOFT, 620, 1.3)
    d.text((66, 430), 'Bigote & Cola · negocio de ejemplo', font=fuente(26, 600), fill=SOFT)
    logo_sitioya(im, (64, H - 104), 54)
    celular_chico(im, (840, 70), pantalla.crop((0, 0, pantalla.width, int(pantalla.width * 1.6))), 280, girar=-3)
    return im


# ---------- Jueves 17: precios claros ----------

PLANES = [
    ('Básica', '$99', 'Tu página con tu logo, colores, fotos, servicios con precios, horario, mapa, WhatsApp y redes. '
     '1 ronda de cambios.'),
    ('Completa', '$199', 'Todo lo de la Básica + varias secciones, catálogo o menú completo, formas de pago, reservas, '
     'galería, perfil de Google y tu dominio propio (el dominio se paga aparte). 2 rondas de cambios.'),
]


def post_precios_claros():
    im = base(1080, 1350)
    d = ImageDraw.Draw(im)
    d.ellipse((640, -260, 1340, 440), fill=BLUSH)
    kicker(d, (70, 80), 'Precios claros')
    titulo(d, (('¿Cuánto cuesta', NAVY), ('tu página?', CORAL)), 136, 92, salto=100)
    d.text((72, 346), 'Hecha a la medida de tu negocio. Pagas una sola vez.', font=fuente(32, 500), fill=SOFT)
    y = 404
    fdesc = fuente(25, 500)
    for nombre, precio, desc in PLANES:
        alto = 88 + len(envolver(d, desc, fdesc, 620)) * int(25 * 1.3) + 22
        sombra(im, (70, y, 1010, y + alto), 34, desp=(0, 12), difuso=22, alfa=28)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((70, y, 1010, y + alto), 34, fill=BLANCO)
        d.text((108, y + 28), nombre, font=fuente(44, 900), fill=NAVY)
        parrafo(d, (108, y + 86), desc, fdesc, SOFT, 620, 1.3)
        fp = fuente(84, 900)
        d.text((972 - texto_ancho(d, precio, fp), y + 22), precio, font=fp, fill=CORAL_D)
        y += alto + 12
    d.rounded_rectangle((70, y, 1010, y + 156), 34, fill=MENTA_CLARO)
    d.text((108, y + 24), 'Mantenimiento opcional', font=fuente(34, 900), fill=NAVY)
    fin_m = parrafo(d, (108, y + 72), '3 cambios chiquitos al mes incluidos. Cambio extra $15.', fuente(24, 500), SOFT, 600,
                    1.3)
    assert fin_m < y + 146, fin_m
    fp = fuente(54, 900)
    t = '$29/mes'
    d.text((972 - texto_ancho(d, t, fp), y + 46), t, font=fp, fill=NAVY)
    y += 156 + 20
    fin = boton_cierre(d, y, [('Escríbenos al WhatsApp ', False), ('6919-7559', True)], tam=38)
    parrafo(d, (540, fin + 14), 'o por DM a @sitioya.pty', fuente(28, 600), SOFT, 900, 1.2, centrado=True)
    assert fin + 50 < 1215, fin
    pie_simple(im)
    return im


def story_precios():
    im = base(1080, 1920)
    d = ImageDraw.Draw(im)
    d.ellipse((620, -220, 1380, 540), fill=BLUSH)
    d.ellipse((-300, 1500, 420, 2220), fill=MENTA_CLARO)
    logo_sitioya(im, (80, 250), 76)
    d = ImageDraw.Draw(im)
    titulo(d, (('Tu página', NAVY), ('a la medida', CORAL)), 400, 116, x=76, salto=126)
    y = 700
    for nombre, precio, fondo, color in (('Básica', '$99', BLANCO, NAVY), ('Completa', '$199', NAVY, CREMA)):
        sombra(im, (80, y, 1000, y + 190), 40, desp=(0, 14), difuso=24, alfa=34)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((80, y, 1000, y + 190), 40, fill=fondo)
        d.text((130, y + 58), nombre, font=fuente(66, 900), fill=color)
        fp = fuente(112, 900)
        d.text((950 - texto_ancho(d, precio, fp), y + 30), precio, font=fp, fill=CORAL if fondo == NAVY else CORAL_D)
        y += 220
    y = parrafo(d, (80, y + 20), 'Pagas una sola vez. Mantenimiento opcional $29/mes.', fuente(40, 600), SOFT, 920, 1.3)
    d.text((80, y + 40), 'Escríbenos al 6919-7559', font=fuente(52, 900), fill=NAVY)
    # espacio para el sticker de link a WhatsApp
    caja_punteada(d, (230, y + 150, 850, y + 290), 44, '#E9CDB4')
    return im


# ---------- Viernes 18: carrusel de preguntas frecuentes ----------
# Respuestas sacadas de las preguntas frecuentes de sitioya.vercel.app (index.html).

PREGUNTAS = [
    ('¿Cuánto tarda?', 'Normalmente entre 2 y 5 días desde que nos mandas tus fotos, textos y precios.',
     'La Completa puede tomar unos días más porque lleva más secciones.'),
    ('¿El dominio está incluido?', 'En la Completa te conectamos tu dominio propio, por ejemplo tunegocio.com.',
     'El dominio se paga aparte y cuesta unos $12-15 al año.'),
    ('¿Cómo pago?', 'Por Yappy o transferencia, y pagas una sola vez.',
     'El mantenimiento mensual es opcional, solo si quieres que nosotros hagamos los cambios.'),
    ('¿Necesito saber programar?', 'No. Nosotros la hacemos y la publicamos.',
     'Tú nos mandas tus fotos, precios y horario, y nos dices qué te gustaría.'),
]
TOTAL_FAQ = len(PREGUNTAS) + 2


def faq_portada():
    im = base(1080, 1350)
    d = ImageDraw.Draw(im)
    d.ellipse((560, 520, 1300, 1260), fill=BLUSH)
    d.ellipse((-200, 1040, 220, 1460), fill=MENTA_CLARO)
    pastilla(d, (70, 80), 'PREGUNTAS FRECUENTES', fuente(30, 900), CORAL, NAVY, pad=(30, 16))
    titulo(d, (('Lo que todos', NAVY), ('nos preguntan', CORAL)), 170, 112, salto=120)
    parrafo(d, (72, 440), 'Cuánto tarda, el dominio, cómo pagar y más.', fuente(38, 600), SOFT, 480, 1.3)
    d.text((72, 680), 'Desliza →', font=fuente(36, 800), fill=CORAL_D)
    for i, (x, y, giro) in enumerate(((590, 560, 5), (630, 760, -4), (580, 950, 3))):
        t = Image.new('RGBA', (330, 170), (0, 0, 0, 0))
        g = ImageDraw.Draw(t)
        g.rounded_rectangle((0, 0, 329, 169), 30, fill=BLANCO)
        g.ellipse((26, 26, 92, 92), fill=CORAL if i == 1 else BLUSH)
        fq = fuente(44, 900)
        g.text((59 - texto_ancho(g, '?', fq) / 2, 30), '?', font=fq, fill=NAVY if i == 1 else CORAL_D)
        for j, w in enumerate((0.55, 0.38)):
            g.rounded_rectangle((112, 38 + j * 32, 112 + 190 * w / 0.55, 54 + j * 32), 8, fill='#EDE5DC')
        for j, w in enumerate((0.85, 0.6)):
            g.rounded_rectangle((26, 112 + j * 26, 26 + 278 * w, 124 + j * 26), 6, fill='#F3ECE4')
        t = t.rotate(giro, resample=Image.BICUBIC, expand=True)
        sombra(im, (x + 14, y + 14, x + t.width - 14, y + t.height - 10), 30, desp=(0, 16), difuso=22, alfa=40)
        im.alpha_composite(t, (x, y))
    pie(im, 1, TOTAL_FAQ)
    return im


def faq_slide(n, pregunta, respuesta, extra):
    im = base(1080, 1350)
    d = ImageDraw.Draw(im)
    if n % 2:
        d.ellipse((640, -240, 1340, 460), fill=MENTA_CLARO)
    else:
        d.ellipse((-260, 900, 440, 1600), fill=BLUSH)
    kicker(d, (70, 80), f'Pregunta {n - 1} de {len(PREGUNTAS)}')
    f = fuente(104, 900)
    y = 150
    for linea in envolver(d, pregunta, f, 930):
        d.text((66, y), linea, font=f, fill=NAVY); y += 112
    y += 56
    caja_y = y
    fr, fe = fuente(52, 800), fuente(40, 500)
    lr, le = envolver(d, respuesta, fr, 800), envolver(d, extra, fe, 800)
    alto = 66 + len(lr) * 68 + 30 + len(le) * 54 + 62
    sombra(im, (70, caja_y, 1010, caja_y + alto), 40, desp=(0, 14), difuso=24, alfa=30)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((70, caja_y, 1010, caja_y + alto), 40, fill=BLANCO)
    d.rounded_rectangle((70, caja_y, 86, caja_y + alto), 8, fill=CORAL)
    ty = caja_y + 66
    for linea in lr:
        d.text((122, ty), linea, font=fr, fill=NAVY); ty += 68
    ty += 30
    for linea in le:
        d.text((122, ty), linea, font=fe, fill=SOFT); ty += 54
    assert caja_y + alto < 1080, (pregunta, caja_y + alto)
    d.text((72, 1130), 'Desliza →', font=fuente(34, 800), fill=CORAL_D)
    pie(im, n, TOTAL_FAQ)
    return im


def faq_cierre():
    im = base(1080, 1350, NAVY)
    d = ImageDraw.Draw(im)
    d.ellipse((580, -260, 1340, 500), fill='#24365C')
    y = 300
    for linea, c in (('¿Te quedó', CREMA), ('otra pregunta?', CORAL)):
        f = fuente(104, 900)
        d.text(((1080 - texto_ancho(d, linea, f)) / 2, y), linea, font=f, fill=c); y += 116
    y = parrafo(d, (540, y + 30), 'Escríbenos y te decimos qué página le conviene a tu negocio. Sin compromiso.',
                fuente(36, 500), '#C9D1E3', 820, 1.35, centrado=True)
    fin = boton_cierre(d, y + 50, [('WhatsApp ', False), ('6919-7559', True)])
    parrafo(d, (540, fin + 30), 'o por DM a @sitioya.pty', fuente(32, 700), CREMA, 900, 1.2, centrado=True)
    pie(im, TOTAL_FAQ, TOTAL_FAQ, oscuro=True)
    return im


def story_preguntas():
    im = base(1080, 1920)
    d = ImageDraw.Draw(im)
    d.ellipse((620, -220, 1380, 540), fill=BLUSH)
    d.ellipse((-300, 1500, 420, 2220), fill=MENTA_CLARO)
    logo_sitioya(im, (80, 250), 76)
    d = ImageDraw.Draw(im)
    titulo(d, (('Pregúntanos', NAVY), ('lo que quieras', NAVY), ('de tu página', CORAL)), 420, 108, x=76, salto=118)
    # espacio para el sticker de preguntas
    caja_punteada(d, (110, 840, 970, 1240), 44, '#E9CDB4')
    y = parrafo(d, (80, 1300), 'Te respondemos en las stories.', fuente(52, 800), NAVY, 920, 1.2)
    y = parrafo(d, (80, y + 18), 'Síguenos en @sitioya.pty', fuente(40, 500), SOFT, 920, 1.3)
    caja_punteada(d, (300, y + 40, 780, y + 170), 40, '#E9CDB4')
    return im


def main():
    tmp = os.path.join(VET, 'captura-celular.png')
    vet_arriba = capturar(os.path.join(VET, 'index.html'), tmp)
    vet_serv = capturar(os.path.join(VET, 'index.html'), os.path.join(VET, 'captura-servicios.png'), scroll=1290)
    antes = capturar(os.path.join(RAIZ, 'tools', 'reels', 'antes-barberia.html'),
                     os.path.join(RAIZ, 'redes', 'posts', 'captura-antes-barberia.png'))
    despues = Image.open(os.path.join(RAIZ, 'img', 'shots', 'barberia_mob.jpg')).convert('RGBA')

    guardar(post_lo_que_busca(), POSTS, '13-lo-que-busca-un-cliente.png', (1080, 1350))
    guardar(story_encuesta_dm(), POSTS, '13-story-que-te-preguntan-por-dm.png', (1080, 1920))
    guardar(post_antes_despues_pagina(antes, despues), POSTS, '14-antes-y-despues-pagina.png', (1080, 1350))
    guardar(post_veterinaria(vet_arriba), VET, 'veterinaria-post.png', (1080, 1350))
    guardar(story_veterinaria(vet_serv), VET, 'veterinaria-story.png', (1080, 1920))
    guardar(og_veterinaria(vet_arriba), VET, 'og.jpg', (1200, 630))
    guardar(post_precios_claros(), POSTS, '15-precios-claros.png', (1080, 1350))
    guardar(story_precios(), POSTS, '15-story-precios.png', (1080, 1920))
    guardar(faq_portada(), FAQ, 'faq-1-portada.png', (1080, 1350))
    for i, (p, r, e) in enumerate(PREGUNTAS, 2):
        guardar(faq_slide(i, p, r, e), FAQ, f'faq-{i}-pregunta.png', (1080, 1350))
    guardar(faq_cierre(), FAQ, f'faq-{TOTAL_FAQ}-cierre.png', (1080, 1350))
    guardar(story_preguntas(), POSTS, '16-story-preguntanos.png', (1080, 1920))


if __name__ == '__main__':
    main()
