from datetime import datetime, timedelta, timezone

tz = timezone(timedelta(hours=-3))
hoy = datetime.now(tz).replace(hour=0, minute=0, second=0, microsecond=0)

grilla_lv = [
    ("00", "08", "Música y Repeticiones Vorterix", "Selección musical y lo mejor de la programación."),
    ("08", "10", "No preguntes por Rusia", "Con Mario Pergolini, Nacho Corral, Gabriel Silveira y Dany Jiménez."),
    ("10", "13", "Y qué?", "Con Guillermo Aquino."),
    ("13", "15", "No se pudo (NSP)", "Con Juan Castro."),
    ("17", "19", "Esto no sucedió", "Con Tomás Pergolini."),
    ("19", "21", "Paren la mano", "Con Luquitas Rodríguez y equipo."),
    ("21", "24", "Música y Repeticiones Vorterix", "Selección musical y lo mejor de la programación.")
]

xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<tv generator-info-name="Vorterix-Auto-EPG">',
       '  <channel id="Vorterix.ar">', '    <display-name lang="es">Vorterix</display-name>', '  </channel>']

for i in range(7):
    dia = hoy + timedelta(days=i)
    ds = dia.strftime("%Y%m%d")
    ds_next = (dia + timedelta(days=1)).strftime("%Y%m%d")
    wd = dia.weekday()  # 0=Lunes ... 6=Domingo

    if wd < 5:
        tarde = ("15", "17", "Se nota mucho", "Con Seba Varela del Río y Tomás Rebord.") if wd in (0, 2, 4) else ("15", "17", "Desde el respeto", "Con Germán Beder y Joaquín Cavanna.")
        programas = sorted(grilla_lv + [tarde], key=lambda x: int(x[0]))
        for ini, fin, titulo, desc in programas:
            stop_str = f"{ds_next}000000 -0300" if fin == "24" else f"{ds}{fin}0000 -0300"
            xml.append(f'  <programme start="{ds}{ini}0000 -0300" stop="{stop_str}" channel="Vorterix.ar">')
            xml.append(f'    <title lang="es">{titulo}</title>')
            xml.append(f'    <desc lang="es">{desc}</desc>')
            xml.append('  </programme>')
    else:
        xml.append(f'  <programme start="{ds}000000 -0300" stop="{ds_next}000000 -0300" channel="Vorterix.ar">')
        xml.append('    <title lang="es">Programación Fin de Semana Vorterix</title>')
        xml.append('    <desc lang="es">Música, especiales y repeticiones de la semana.</desc>')
        xml.append('  </programme>')

xml.append('</tv>')

with open("vorterix.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(xml))
