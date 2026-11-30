# Artes del giveaway para la semana 30-nov a 4-dic (mismo estilo que redes_giveaway.py):
#   jueves 3-dic: story "Último día del giveaway"
#   viernes 4-dic: post + story "¡Tenemos ganador!"
# El nombre del ganador no se sabe todavía: sin GANADOR el arte no lleva nombre (va en el
# caption como [ganador]) y la story deja un recuadro para el sticker de mención.
# Cuando se sepa:  GANADOR="@usuario" python3 tools/redes_giveaway_semana.py
import os
import sys

from PIL import ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from redes_heladeria import (  # noqa: E402
    BLUSH, CORAL, CORAL_D, CREMA, MENTA, NAVY, SOFT,
    base, caja_punteada, envolver, fuente, logo_sitioya, pastilla, texto_ancho,
)
from redes_posts import MENTA_CLARO, SALIDA  # noqa: E402
from redes_promo import NOMBRE, USUARIO, lineas  # noqa: E402
from redes_giveaway import INCLUYE, reglas  # noqa: E402

GANADOR = os.environ.get('GANADOR', '').strip()


def logo_centrado(im, y, tam=64):
    d = ImageDraw.Draw(im)
    f_logo = fuente(int(tam * 0.62), 900)
    ancho = tam + tam * 0.22 + texto_ancho(d, 'SitioYa', f_logo)
    logo_sitioya(im, ((im.width - ancho) / 2, y), tam)
    return ImageDraw.Draw(im)


def firma(d, W, y, tam=34):
    fn = fuente(tam, 900)
    d.text(((W - texto_ancho(d, NOMBRE, fn)) / 2, y), NOMBRE, font=fn, fill=NAVY)
    fu = fuente(tam - 4, 700)
    d.text(((W - texto_ancho(d, USUARIO, fu)) / 2, y + tam * 1.45), USUARIO, font=fu, fill=SOFT)
    return y + tam * 1.45 + fu.size


def ultimo_dia_story():
    W, H = 1080, 1920
    im = base(W, H)
    d = ImageDraw.Draw(im)
    d.ellipse((620, -220, 1380, 540), fill=BLUSH)
    d.ellipse((-300, 1400, 420, 2120), fill=MENTA_CLARO)
    d = logo_centrado(im, 150)
    pastilla(d, (W / 2, 250), 'ÚLTIMO DÍA', fuente(46, 900), CORAL, NAVY, pad=(38, 18), centro=True)
    f = fuente(112, 900)
    y = lineas(d, (W / 2, 350), ('Hoy cierra', 'el giveaway'), f, NAVY, centrado=True, ancho_max=990)
    fp = fuente(62, 900)
    y = lineas(d, (W / 2, y + 20), ('Gana tu página', 'web Básica gratis'), fp, CORAL_D, centrado=True,
               ancho_max=990)
    fi = fuente(32, 500)
    y = lineas(d, (W / 2, y + 16), envolver(d, INCLUYE, fi, 900), fi, SOFT, interlineado=1.32,
               centrado=True, ancho_max=940)
    caja_r = (70, y + 36, W - 70, y + 36 + 290)
    d = reglas(im, caja_r, 38, 16)
    # caja azul: cuándo se anuncia
    caja_f = (70, caja_r[3] + 24, W - 70, caja_r[3] + 24 + 170)
    d.rounded_rectangle(caja_f, 34, fill=NAVY)
    f1, f2 = fuente(36, 800), fuente(52, 900)
    cy = caja_f[1] + 30
    for t, ff, c in (('Anunciamos al ganador mañana', f1, CREMA), ('viernes 4 de diciembre', f2, CORAL)):
        d.text(((W - texto_ancho(d, t, ff)) / 2, cy), t, font=ff, fill=c)
        cy += ff.size * 1.35
    # recuadro para el sticker de link o mención al post del giveaway
    y = caja_f[3] + 30
    caja_punteada(d, (300, y, 780, y + 110), 40, '#E9CDB4')
    fy = firma(d, W, y + 140)
    assert fy < H - 190, fy  # arriba de la barra de responder
    return im


def ganador_feed():
    W, H = 1080, 1350
    im = base(W, H)
    d = ImageDraw.Draw(im)
    d.ellipse((560, -160, 1340, 620), fill=MENTA_CLARO)
    d.ellipse((-340, 820, 320, 1480), fill=BLUSH)
    d = logo_centrado(im, 70, 58)
    pastilla(d, (W / 2, 170), 'GIVEAWAY', fuente(40, 900), CORAL, NAVY, pad=(32, 16), centro=True)
    f = fuente(118, 900)
    y = lineas(d, (W / 2, 270), ('¡Tenemos',), f, NAVY, centrado=True, ancho_max=980)
    y = lineas(d, (W / 2, y), ('ganador!',), f, CORAL_D, centrado=True, ancho_max=980)
    # caja del ganador
    caja = (110, y + 40, W - 110, y + 40 + 300)
    d.rounded_rectangle(caja, 40, fill=NAVY)
    cy = caja[1] + 50
    f1 = fuente(40, 800)
    t = 'Felicidades a'
    d.text(((W - texto_ancho(d, t, f1)) / 2, cy), t, font=f1, fill=MENTA)
    cy += 74
    if GANADOR:
        fg = fuente(76, 900)
        while texto_ancho(d, GANADOR, fg) > (caja[2] - caja[0]) - 80:
            fg = fuente(fg.size - 4, 900)
        d.text(((W - texto_ancho(d, GANADOR, fg)) / 2, cy), GANADOR, font=fg, fill=CORAL)
    else:
        fg = fuente(60, 900)
        for t in ('nuestro ganador', '(lo etiquetamos abajo)'):
            ff = fg if t.startswith('nuestro') else fuente(34, 600)
            d.text(((W - texto_ancho(d, t, ff)) / 2, cy), t, font=ff, fill=CORAL if ff is fg else CREMA)
            cy += ff.size * 1.4
    y = caja[3] + 46
    fp = fuente(44, 900)
    y = lineas(d, (W / 2, y), ('Se gana su página', 'web Básica gratis'), fp, NAVY, centrado=True,
               ancho_max=980, interlineado=1.15)
    fi = fuente(32, 500)
    y = lineas(d, (W / 2, y + 14), ('Gracias a todos los que participaron.',), fi, SOFT, centrado=True,
               ancho_max=980)
    fy = firma(d, W, y + 40, 30)
    assert fy < H - 30, fy
    return im


def ganador_story():
    W, H = 1080, 1920
    im = base(W, H)
    d = ImageDraw.Draw(im)
    d.ellipse((-320, 560, 520, 1400), fill=BLUSH)
    d.ellipse((600, 440, 1440, 1280), fill=MENTA_CLARO)
    d = logo_centrado(im, 150)
    pastilla(d, (W / 2, 250), 'GIVEAWAY', fuente(44, 900), CORAL, NAVY, pad=(36, 18), centro=True)
    f = fuente(128, 900)
    y = lineas(d, (W / 2, 350), ('¡Tenemos',), f, NAVY, centrado=True, ancho_max=990)
    y = lineas(d, (W / 2, y), ('ganador!',), f, CORAL_D, centrado=True, ancho_max=990)
    f1 = fuente(46, 800)
    t = 'Felicidades a'
    d.text(((W - texto_ancho(d, t, f1)) / 2, y + 30), t, font=f1, fill=NAVY)
    caja = (140, y + 110, W - 140, y + 110 + 200)
    if GANADOR:
        d.rounded_rectangle(caja, 40, fill=NAVY)
        fg = fuente(80, 900)
        while texto_ancho(d, GANADOR, fg) > (caja[2] - caja[0]) - 80:
            fg = fuente(fg.size - 4, 900)
        d.text(((W - texto_ancho(d, GANADOR, fg)) / 2, (caja[1] + caja[3]) / 2 - fg.size * 0.62), GANADOR,
               font=fg, fill=CORAL)
    else:
        caja_punteada(d, caja, 44, '#E9CDB4')  # aquí va el sticker de mención del ganador
    y = caja[3] + 60
    fp = fuente(62, 900)
    y = lineas(d, (W / 2, y), ('Se gana su página', 'web Básica gratis'), fp, CORAL_D, centrado=True,
               ancho_max=990, interlineado=1.12)
    fi = fuente(34, 500)
    y = lineas(d, (W / 2, y + 20), ('Gracias a todos los que participaron.', '¿Quieres la tuya? Escríbenos'),
               fi, SOFT, centrado=True, ancho_max=990, interlineado=1.35)
    caja_f = (70, y + 30, W - 70, y + 30 + 150)
    d.rounded_rectangle(caja_f, 34, fill=NAVY)
    f2 = fuente(44, 900)
    t = 'WhatsApp 6919-7559'
    d.text(((W - texto_ancho(d, t, f2)) / 2, (caja_f[1] + caja_f[3]) / 2 - f2.size * 0.62), t, font=f2,
           fill=CREMA)
    fy = firma(d, W, caja_f[3] + 30)
    assert fy < H - 190, fy
    return im


def main():
    for nombre, hacer, tam in (('giveaway-ultimo-dia-story-1080x1920.png', ultimo_dia_story, (1080, 1920)),
                               ('giveaway-ganador-1080x1350.png', ganador_feed, (1080, 1350)),
                               ('giveaway-ganador-story-1080x1920.png', ganador_story, (1080, 1920))):
        im = hacer()
        assert im.size == tam, (nombre, im.size)
        im.convert('RGB').save(os.path.join(SALIDA, nombre), optimize=True)
        print(nombre, im.size)


if __name__ == '__main__':
    main()
