# Arma redes/semana/<fecha>/ (se publica en sitioya.vercel.app/redes/semana/<fecha>/):
# los archivos de cada día + dia.json + dia.md (captions) + index.html con botones de descarga.
# También escribe redes/semana/programados.json (copia de lo que el bot de WhatsApp manda solo cada mañana;
# las entradas nuevas se agregan a mano en ~/whatsapp-nube/programados.json sin tocar las viejas)
# y redes/semana/index.html con todas las semanas (la más nueva arriba) + og.jpg para la vista previa.
# Para una semana nueva: agrega sus días en SEMANAS (las artes salen de tools/redes_semana_*.py y los reels
# de tools/reels/hacer_reels.sh) y corre: python3 tools/armar_semana.py
import html
import json
import os
import shutil

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(RAIZ, 'redes', 'semana')
WEB = 'https://sitioya.vercel.app/redes/semana'
HT = '#Panamá #EmprendedoresPanamá #NegociosPanamá #PáginaWeb #SitioYa'
HTG = HT + ' #Giveaway'

P, V, E = 'redes/posts', 'redes/videos', 'redes/ejemplo-heladeria'
R = 'redes/ejemplo-reposteria'
VT, F = 'redes/ejemplo-veterinaria', 'redes/preguntas-frecuentes'

SEMANA_1 = [
    ('2026-11-30', 'Lunes 30 de noviembre', 'Post "3 cosas que pierde tu negocio sin página"', [
        ('post', f'{P}/10-tres-cosas-que-pierde-tu-negocio.png', '01-post-tres-cosas-que-pierde-tu-negocio.png',
         '3 cosas que pierde tu negocio sin página: clientes que te buscan, tiempo contestando lo mismo y pedidos '
         'cuando estás ocupado. Guárdalo para cuando lo necesites\n\n' + HT),
        ('post', f'{P}/11-pagina-y-no-solo-instagram.png', '02-post-pagina-y-no-solo-instagram.png',
         'Instagram para que te conozcan y tu página para que te compren: tus productos ordenados, tus precios y tu '
         'horario a la vista y todo siempre en el mismo lugar. ¿Tu negocio ya tiene página o solo redes? Cuéntanos '
         'en los comentarios\n\n' + HT),
        ('story', f'{P}/giveaway-story-1080x1920.png', '03-story-giveaway.png',
         'Story para recordar el giveaway. Ponle el sticker de link o comparte el post del giveaway encima. '
         'Texto opcional: "Todavía estás a tiempo: participa hasta el jueves 3 de diciembre"'),
    ]),
    ('2026-12-01', 'Martes 1 de diciembre', 'Video antes/después', [
        ('reel', f'{V}/antes-despues.mp4', '01-reel-antes-despues.mp4',
         '¿Sigues vendiendo solo por DM? Con tu página, tus precios, tu horario y cómo llegar ya están a la vista, '
         'y te escriben directo para pedir. Escríbenos por WhatsApp al 6919-7559\n\n' + HT),
        ('portada', f'{V}/antes-despues.jpg', '02-portada-reel-antes-despues.jpg',
         'Portada del reel antes/después (se elige al subir el reel).'),
        ('post', f'{P}/6-antes-y-despues.png', '03-post-antes-y-despues.png',
         'Antes: te buscan y no te encuentran. Después: tu página con tus precios, tu horario y tu link para '
         'compartir. ¿Quieres pasar al después? Escríbenos por WhatsApp al 6919-7559\n\n' + HT),
    ]),
    ('2026-12-02', 'Miércoles 2 de diciembre', 'Post ejemplo de la semana (repostería) + story encuesta', [
        ('post', f'{R}/reposteria-post.png', '01-post-ejemplo-reposteria.png',
         'Ejemplo de la semana: Repostería. Así podría quedar la página de tu negocio: tu menú con precios, '
         'galería de fotos, horario y un botón para pedir por WhatsApp. Mírala en vivo en '
         'sitioya.vercel.app/redes/semana/reposteria (negocio y precios de ejemplo). ¿Quieres la tuya? '
         'Escríbenos por WhatsApp al 6919-7559\n\n' + HT),
        ('story', f'{E}/story-encuesta.png', '02-story-encuesta.png',
         'Story. En el recuadro grande va el sticker de encuesta "¿Tu negocio tiene página web?" con Sí / No. '
         'En el recuadro chico de abajo va el sticker de mención @sitioya.pty.'),
    ]),
    ('2026-12-03', 'Jueves 3 de diciembre', 'Video "cómo funciona" + último día del giveaway', [
        ('reel', f'{V}/como-funciona.mp4', '01-reel-como-funciona.mp4',
         'Tu página web en 3 pasos: 1. Escríbenos 2. Te armamos un ejemplo de tu página 3. Lista en pocos días y '
         'compartes tu link. Escríbenos por WhatsApp al 6919-7559\n\n' + HT),
        ('portada', f'{V}/como-funciona.jpg', '02-portada-reel-como-funciona.jpg',
         'Portada del reel cómo funciona (se elige al subir el reel).'),
        ('post', f'{P}/2-como-funciona.png', '03-post-como-funciona.png',
         '¿Cómo funciona? 1. Escríbenos 2. Te armamos un ejemplo de tu página 3. Lista en pocos días y compartes '
         'tu link. Escríbenos por WhatsApp al 6919-7559 y empezamos\n\n' + HT),
        ('story', f'{P}/giveaway-ultimo-dia-story-1080x1920.png', '04-story-ultimo-dia-giveaway.png',
         'Story: ÚLTIMO DÍA del giveaway. En el recuadro punteado pon el sticker de link al post del giveaway '
         '(o compártelo encima). Texto para la story o para un post corto: "Hoy es el último día para participar '
         'en el giveaway: sigue a @sitioya.pty, dale like al post y etiqueta a 2 amigos que tengan negocio. '
         'Mañana viernes 4 de diciembre anunciamos al ganador"\n\n' + HTG),
    ]),
    ('2026-12-04', 'Viernes 4 de diciembre', 'Anuncio del ganador del giveaway', [
        ('post', f'{P}/giveaway-ganador-1080x1350.png', '01-post-ganador-giveaway.png',
         '¡Tenemos ganador del giveaway! Felicidades @josephhanonog, te ganaste tu página web Básica gratis. Te '
         'escribimos por mensaje para empezar.\n\nGracias a todos los que participaron. Si quieres la página de tu '
         'negocio, escríbenos por WhatsApp al 6919-7559.\n\nMarco Eisenman y Camille Shabetay\n\n' + HTG),
        ('story', f'{P}/giveaway-ganador-story-1080x1920.png', '02-story-ganador-giveaway.png',
         'Story del ganador. En el recuadro punteado va el sticker de mención de @josephhanonog. Súbela antes de '
         'Shabat, junto con el post. Después sube como otra story el video del sorteo que quedó en tu celular de '
         'App Sorteos (la prueba), también con la mención de @josephhanonog. Ese video no está en esta página.'),
    ]),
]

SLIDE = 'Slide {} de 6 del carrusel (súbelas juntas y en orden).'
SEMANA_2 = [
    ('2026-12-14', 'Lunes 14 de diciembre', 'Post "Lo que un cliente busca antes de escribirte" + story encuesta', [
        ('post', f'{P}/13-lo-que-busca-un-cliente.png', '01-post-lo-que-busca-un-cliente.png',
         'Antes de escribirte, tu cliente quiere saber 4 cosas: qué vendes, cuánto cuesta, dónde y cuándo estás, y '
         'cómo pedirte. Si eso ya está a la vista, te escribe listo para comprar. ¿Tu negocio lo tiene? Guárdalo '
         'para revisarlo\n\n' + HT),
        ('story', f'{P}/13-story-que-te-preguntan-por-dm.png', '02-story-encuesta-dm.png',
         'Story. En el recuadro grande va el sticker de encuesta "¿Qué te preguntan más por DM?" con las opciones '
         'Precio / Horario. En el recuadro chico de abajo va el sticker de mención @sitioya.pty.'),
    ]),
    ('2026-12-15', 'Martes 15 de diciembre',
     'Reel antes/después "¿Tu página se ve así?" + post (comparte el reel también en tu story)', [
        ('reel', f'{V}/pagina-vieja.mp4', '01-reel-antes-despues-pagina.mp4',
         '¿Tu página se ve así en el celular? Letra chiquita, sin precios y sin forma de reservar. Hecha a la '
         'medida (aquí, una barbería de ejemplo), tus clientes ven tus servicios con precio y te escriben directo '
         'por WhatsApp para reservar. ¿La tuya necesita un cambio? Escríbenos por WhatsApp al 6919-7559\n\n' + HT),
        ('portada', f'{V}/pagina-vieja.jpg', '02-portada-reel-antes-despues-pagina.jpg',
         'Portada del reel antes/después (se elige al subir el reel).'),
        ('post', f'{P}/14-antes-y-despues-pagina.png', '03-post-antes-y-despues-pagina.png',
         'Antes y después: la misma barbería de ejemplo con una página vieja y con una página hecha a la medida. '
         'Se ve bien en el celular, los precios están a la vista y se reserva por WhatsApp en un toque. Escríbenos '
         'por WhatsApp al 6919-7559 y te decimos cómo quedaría la tuya\n\n' + HT),
    ]),
    ('2026-12-16', 'Miércoles 16 de diciembre', 'Post ejemplo de la semana (veterinaria) + story con link', [
        ('post', f'{VT}/veterinaria-post.png', '01-post-ejemplo-veterinaria.png',
         'Ejemplo de la semana: Veterinaria. Así podría quedar la página de tu negocio: servicios con precio, citas '
         'por WhatsApp, tu horario y las preguntas de siempre ya respondidas. Mírala en vivo en '
         'sitioya.vercel.app/redes/ejemplo-veterinaria (negocio y precios de ejemplo). ¿Quieres la tuya? '
         'Escríbenos por WhatsApp al 6919-7559\n\n' + HT),
        ('story', f'{VT}/veterinaria-story.png', '02-story-link-veterinaria.png',
         'Story. En el recuadro punteado de la izquierda va el sticker de link con '
         'https://sitioya.vercel.app/redes/ejemplo-veterinaria/ (texto del sticker: "Mírala en vivo"). En el '
         'recuadro de abajo va el sticker de mención @sitioya.pty.'),
    ]),
    ('2026-12-17', 'Jueves 17 de diciembre', 'Post precios claros + story', [
        ('post', f'{P}/15-precios-claros.png', '01-post-precios-claros.png',
         'Precios claros: Básica $99 y Completa $199, las dos hechas a la medida de tu negocio. Pagas una sola vez '
         'y el mantenimiento de $29/mes es opcional. Escríbenos por WhatsApp al 6919-7559 o por DM y te decimos '
         'cuál te conviene\n\n' + HT),
        ('story', f'{P}/15-story-precios.png', '02-story-precios.png',
         'Story. En el recuadro punteado va el sticker de link con https://wa.me/50769197559 (texto del sticker: '
         '"Escríbenos por WhatsApp").'),
    ]),
    ('2026-12-18', 'Viernes 18 de diciembre',
     'Carrusel preguntas frecuentes + story de preguntas (súbelo antes de Shabat)', [
        ('carrusel', f'{F}/faq-1-portada.png', '01-carrusel-1-portada.png',
         'Lo que todos nos preguntan: cuánto tarda, si el dominio está incluido, cómo se paga y si necesitas saber '
         'programar. Desliza, y si te queda otra duda escríbenos por DM o al WhatsApp 6919-7559\n\n'
         'Marco Eisenman y Camille Shabetay\n\n' + HT),
        ('carrusel', f'{F}/faq-2-pregunta.png', '02-carrusel-2-cuanto-tarda.png', SLIDE.format(2)),
        ('carrusel', f'{F}/faq-3-pregunta.png', '03-carrusel-3-dominio.png', SLIDE.format(3)),
        ('carrusel', f'{F}/faq-4-pregunta.png', '04-carrusel-4-como-pago.png', SLIDE.format(4)),
        ('carrusel', f'{F}/faq-5-pregunta.png', '05-carrusel-5-programar.png', SLIDE.format(5)),
        ('carrusel', f'{F}/faq-6-cierre.png', '06-carrusel-6-cierre.png', SLIDE.format(6)),
        ('story', f'{P}/16-story-preguntanos.png', '07-story-preguntanos.png',
         'Story. En el recuadro grande va el sticker de preguntas con el texto "Pregúntanos lo que quieras de tu '
         'página". En el recuadro de abajo va el sticker de mención @sitioya.pty. Súbela junto con el carrusel, '
         'antes de Shabat.'),
    ]),
]

# la más nueva arriba en el índice
SEMANAS = [
    ('Semana del 14 al 18 de diciembre', SEMANA_2),
    ('Semana del 30 de noviembre al 4 de diciembre', SEMANA_1),
]
DIAS = [dia for _, dias in reversed(SEMANAS) for dia in dias]
OG = f'{WEB}/og.jpg'


def og_tags(titulo, descripcion, url):
    t, dsc = html.escape(titulo), html.escape(descripcion)
    return (f'<meta property="og:type" content="website"><meta property="og:title" content="{t}">'
            f'<meta property="og:description" content="{dsc}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{OG}"><meta property="og:image:width" content="1200">'
            f'<meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{dsc}">'
            f'<meta name="twitter:image" content="{OG}">')


def imagen_og():
    """redes/semana/og.jpg (1200x630): vista previa del link de la semana en WhatsApp."""
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from PIL import Image, ImageDraw
    from redes_heladeria import BLUSH, CORAL, CREMA, NAVY, SOFT, fuente, logo_sitioya
    im = Image.new('RGBA', (1200, 630), CREMA)
    d = ImageDraw.Draw(im)
    d.ellipse((760, -200, 1400, 440), fill=BLUSH)
    d.ellipse((-160, 430, 260, 850), fill='#DDF4EC')
    logo_sitioya(im, (80, 80), 70)
    d = ImageDraw.Draw(im)
    d.text((76, 210), 'Contenido', font=fuente(112, 900), fill=NAVY)
    d.text((76, 330), 'de la semana', font=fuente(112, 900), fill=CORAL)
    d.text((82, 490), 'Piezas para descargar y captions para copiar · @sitioya.pty', font=fuente(30, 600), fill=SOFT)
    im.convert('RGB').save(os.path.join(SALIDA, 'og.jpg'), quality=88, optimize=True)


def main():
    # antes de borrar nada, confirmar que están las piezas de TODOS los días (si falta una, no se toca ninguna carpeta)
    faltan = [f'{fecha}: {origen}' for fecha, _, _, piezas in DIAS for _, origen, _, _ in piezas
              if not os.path.isfile(os.path.join(RAIZ, origen))]
    if faltan:
        raise SystemExit('Faltan piezas, no se tocó nada:\n' + '\n'.join(faltan))
    os.makedirs(SALIDA, exist_ok=True)
    programados = []
    for fecha, titulo, plan, piezas in DIAS:
        carpeta = os.path.join(SALIDA, fecha)
        if os.path.isdir(carpeta):
            shutil.rmtree(carpeta)
        os.makedirs(carpeta)
        lista = []
        for tipo, origen, nombre, caption in piezas:
            shutil.copy2(os.path.join(RAIZ, origen), os.path.join(carpeta, nombre))
            lista.append({'tipo': tipo, 'archivo': nombre, 'url': f'{WEB}/{fecha}/{nombre}', 'caption': caption})
        dia = {'fecha': fecha, 'titulo': titulo, 'plan': plan, 'link': f'{WEB}/{fecha}/', 'piezas': lista}
        with open(os.path.join(carpeta, 'dia.json'), 'w', encoding='utf-8') as f:
            json.dump(dia, f, ensure_ascii=False, indent=2)
        md = [f'# {titulo} · {plan}', '', f'Link: {WEB}/{fecha}/', '']
        for p in lista:
            md += [f'## {p["archivo"]} ({p["tipo"]})', p['url'], '', p['caption'], '']
        with open(os.path.join(carpeta, 'dia.md'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(md))
        tarjetas = []
        for p in lista:
            # el video lleva de imagen la portada del reel (si el día la tiene), así no se ve vacío antes de darle play
            poster = next((f' poster="{x["archivo"]}"' for x in lista if x['tipo'] == 'portada'), '')
            vista = (f'<video src="{p["archivo"]}"{poster} controls preload="metadata" playsinline></video>'
                     if p['archivo'].endswith('.mp4') else f'<img src="{p["archivo"]}" alt="" loading="lazy">')
            tarjetas.append(
                f'<figure>{vista}<figcaption><b>{html.escape(p["archivo"])}</b>'
                f'<p>{html.escape(p["caption"]).replace(chr(10), "<br>")}</p>'
                f'<a class="b" href="{p["archivo"]}" download>Descargar</a></figcaption></figure>')
        pagina = (
            '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" '
            'content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
            f'<title>{html.escape(titulo)} · SitioYa</title><link rel="icon" href="/favicon.svg">'
            + og_tags(f'{titulo} · SitioYa', plan, f'{WEB}/{fecha}/') + '<style>'
            'body{margin:0;font-family:system-ui,-apple-system,sans-serif;background:#FFF6EC;color:#1B2A4A}'
            'main{max-width:1100px;margin:0 auto;padding:32px 16px}h1{margin:0 0 6px}.s{color:#5B6680;margin:0 0 28px}'
            '.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:24px}'
            'figure{margin:0;background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 10px 30px rgba(27,42,74,.08)}'
            'img,video{width:100%;display:block}figcaption{padding:16px 18px 20px}'
            'figcaption p{color:#5B6680;margin:8px 0 14px;line-height:1.4}'
            '.b{display:inline-block;background:#FF6B5B;color:#1B2A4A;font-weight:800;padding:10px 18px;'
            'border-radius:99px;text-decoration:none}</style></head><body><main>'
            f'<h1>{html.escape(titulo)}</h1><p class="s">{html.escape(plan)}. Toca Descargar en cada pieza; el '
            'texto de abajo es el caption para copiar.</p><div class="g">' + ''.join(tarjetas) +
            '</div></main></body></html>')
        with open(os.path.join(carpeta, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(pagina)
        programados.append({
            'id': f'sitioya-semana-{fecha}', 'quien': 'sitioya_grupo', 'fecha': fecha, 'desde': '08:00', 'hasta': '10:00',
            'texto': f'Cam, lo de hoy ({titulo.split(" ")[0].lower()}): {plan}. Te van las piezas con su caption '
                     f'para copiar. Todo para descargar: {WEB}/{fecha}/',
            'piezas': [{'url': p['url'], 'caption': p['caption']} for p in lista if p['tipo'] != 'portada'],
        })
        print(fecha, len(lista), 'piezas')
    with open(os.path.join(SALIDA, 'programados.json'), 'w', encoding='utf-8') as f:
        json.dump(programados, f, ensure_ascii=False, indent=2)
    # Índice: un solo link con todas las semanas (la más nueva arriba)
    bloques = ''.join(
        f'<h2>{html.escape(nombre)}</h2>' + ''.join(
            f'<a class="d" href="{fecha}/"><b>{html.escape(titulo)}</b><span>{html.escape(plan)} · '
            f'{len(piezas)} piezas</span></a>' for fecha, titulo, plan, piezas in dias)
        for nombre, dias in SEMANAS)
    indice = (
        '<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" '
        'content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">'
        '<title>Contenido de la semana · SitioYa</title><link rel="icon" href="/favicon.svg">'
        + og_tags('Contenido de la semana · SitioYa', 'Piezas para descargar y captions para copiar de @sitioya.pty.',
                  f'{WEB}/') + '<style>'
        'body{margin:0;font-family:system-ui,-apple-system,sans-serif;background:#FFF6EC;color:#1B2A4A}'
        'main{max-width:700px;margin:0 auto;padding:32px 16px}h1{margin:0 0 6px}.s{color:#5B6680;margin:0 0 24px}'
        'h2{font-size:19px;margin:30px 0 12px}'
        '.d{display:block;background:#fff;border-radius:18px;padding:16px 20px;margin:0 0 14px;color:inherit;'
        'text-decoration:none;box-shadow:0 10px 30px rgba(27,42,74,.08)}.d span{display:block;color:#5B6680;'
        'margin-top:4px}</style></head><body><main><h1>Contenido de la semana</h1><p class="s">Toca el día: '
        'adentro están las piezas para descargar y el caption de cada una para copiar.</p>' + bloques +
        '</main></body></html>')
    with open(os.path.join(SALIDA, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(indice)
    imagen_og()


if __name__ == '__main__':
    main()
