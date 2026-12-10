"""Convierte src/ y build.py de la DL02 (repo ruta-dl02, rama fuente) en ALLENDE 2027.
Se corre UNA vez sobre una copia limpia, desde la raíz:  python3 tools/allende_patch.py
Para traer cambios nuevos de la DL02: copiar su src/ y build.py encima y volver a correrlo.
Cada cambio se verifica: si la DL02 cambió un texto, el script se detiene y dice cuál."""
import glob, os, re
if os.path.exists('src/js/15-davidsito.js'): os.replace('src/js/15-davidsito.js', 'src/js/15-asistente.js')
F = [f for f in sorted(glob.glob('src/js/*.js') + glob.glob('src/css/*.css')) if 'mascota' not in f] + ['src/index.html', 'src/sw.js', 'build.py']
T = {f: open(f, encoding='utf-8').read() for f in F}
AZUL, CELESTE = '#0b4ea2', '#1c86d9'

def rep(f, a, b, n=None):
    f = 'src/' + f if f != 'build.py' else f; c = T[f].count(a)
    assert c and (n is None or c == n), ('no encontré', f, a[:90], c); T[f] = T[f].replace(a, b)

def todo(a, b):
    assert any(a in t for t in T.values()), ('no encontré', a)
    for f in F: T[f] = T[f].replace(a, b)

# ---------- 1. colores: azul PAN en lugar de rojo PRI ----------
def color(a, b, salvo=()):
    for f in F:
        if f not in salvo: T[f] = re.sub('(?i)' + a, b, T[f])
rep('css/00-base.css', '--ok: #009a44', '--ok: @OK@'); rep('css/00-base.css', '--warn: #ce1126', '--warn: #d93025')
for f, n in (('css/00-base.css', 2), ('css/21-maestra.css', 1)):
    rep(f, 'linear-gradient(90deg, #009a44 0 33.33%, #e9e9e9 33.33% 66.66%, #ce1126 66.66%)', f'linear-gradient(90deg, {AZUL} 0 33.33%, #e9e9e9 33.33% 66.66%, {CELESTE} 66.66%)', n)
rep('css/17-pulido-general.css', 'linear-gradient(90deg, #fff 0 33%, #009a44 33% 66%, #ce1126 66%)', f'linear-gradient(90deg, #fff 0 33%, {CELESTE} 33% 66%, #fff 66%)')
rep('css/17-pulido-general.css', '#e21b33, #ce1126', '#2a73cf, ' + AZUL); rep('css/17-pulido-general.css', '#ce112640', AZUL + '40'); rep('css/17-pulido-general.css', '--c: #ce1126', '--c: ' + CELESTE)
rep('css/17-pulido-general.css', '#e0283f', '#2a73cf'); rep('css/17-pulido-general.css', '#e8455a, #b70e2a', '#3f86dd, ' + AZUL); rep('css/17-pulido-general.css', '#10b65a', '#3aa0ee')
rep('css/00-base.css', '#ff9aa8', '#8ab8f5'); rep('index.html', '#ec7a86', '#7fa8dc')
color('#009a44', CELESTE); color('#00923f', CELESTE); color('#006847', CELESTE); color('#ce1126', AZUL, ('src/css/09-agenda.css', 'src/css/06-listas-compactas.css'))
color('#c8102e', AZUL); color('#1d4f9c', AZUL); color('#1f5fbf', AZUL)
rep('css/00-base.css', '@OK@', '#009a44')
rep('js/22-animaciones.js', f"'#1a9d2b', '{CELESTE}', '#f2f2f2', '{AZUL}', '#1a9d2b', '#7bd389'", f"'{AZUL}', '{CELESTE}', '#f2f2f2', '{AZUL}', '{CELESTE}', '#8ab8f5'")
rep('js/11-gestorias.js', '💚', '💙')

# ---------- 2. datos propios en el teléfono: no se mezcla con DL02 ni STGO (comparten roberttorress.github.io) ----------
for a, b in (('dl02v3', 'allende27v1'), ('dl02v2', 'allende27v0'), ('dl02photos', 'allende27photos'), ('dl02_ok', 'allende27_ok'), ('dl02-', 'allende27-')): todo(a, b)
rep('sw.js', "ks.filter(k=>k!==V&&k!=='allende27-tiles')", "ks.filter(k=>k.startsWith('allende27-')&&k!==V&&k!=='allende27-tiles')")
rep('index.html', 'Promise.all(k.map(function(x){return caches.delete(x)}))', "Promise.all(k.filter(function(x){return x.indexOf('allende27-')===0}).map(function(x){return caches.delete(x)}))")
rep('index.html', 'Promise.all(r.map(function(x){return x.unregister()}))', "Promise.all(r.filter(function(x){return location.href.indexOf(x.scope)===0}).map(function(x){return x.unregister()}))")

# ---------- 3. mascota: Lalito ----------
todo('Davidsito → Estructura', 'Más → Estructura'); todo('Davidsito', 'Lalito')
for a, b in [('¡Hola! Toca para ver cómo vamos', '¡Hola! Soy Lalito. Toca para ver cómo vamos'), ('\'</div><div class="dvbub"><b>\' +', '\'</div><div class="dvbub"><i class="dvnom">Lalito</i><b>\' +'), ('\'</div><div class="dvsay">\' + msg', '\'</div><div class="dvsay"><i class="dvnom">Lalito</i>\' + msg')]:
    rep('js/15-asistente.js', a, b)

# ---------- 4. candidato, partido y cargo ----------
rep('js/14-estructura.js', 'Candidato · Diputación local', 'Candidato · Presidencia municipal de Allende'); rep('js/14-estructura.js', 'PRI · Fuerza y Corazón por Nuevo León', 'PAN · Ayuntamiento de Allende 2027')
rep('js/14-estructura.js', "slot('sup', 'Suplente', 'Fórmula con David', true)", "slot('sup', 'Planilla (síndicos y regidores)', 'Planilla de Eduardo', true)")
rep('js/14-estructura.js', "'Suplente', P('sup')", "'Planilla', P('sup')"); rep('js/14-estructura.js', '(candidato, suplente,', '(candidato, planilla,')
rep('js/19-vista-maestra.js', 'Diputación local', 'Presidencia municipal'); todo('Diputación local 2024', 'Presidencia municipal 2024')
todo('Cómo lo hará como diputado local', 'Cómo lo hará como presidente municipal')
rep('js/15-asistente.js', '<b>propuestas de David</b> para el Distrito 02', '<b>propuestas de Eduardo</b> para Allende')
todo('David de la Peña', 'Eduardo Leal')

# ---------- 5. partidos: el PAN va solo; el PRI es un contrincante más ----------
rep('js/01-datos.js', "FyC: { c: '%s', n: 'Ganó Fuerza y Corazón', s: 'Fuerza y Corazón' }," % AZUL, "FyC: { c: '%s', n: 'Ganó el PAN', s: 'PAN' }, /* FyC = nuestro bloque; aquí es solo el PAN */\n  PRI: { c: '#c8102e', n: 'Ganó PRI', s: 'PRI' }," % AZUL)
rep('js/01-datos.js', "    ['MC', x.mc],", "    ['PRI', x.pri],\n    ['MC', x.mc],", 1); rep('js/01-datos.js', f"3: '{AZUL}' }}", f"3: '{AZUL}', 4: '{AZUL}' }}")
s = T['src/js/05-mapa.js']; i = s.index("    [\n      'Fuerza y Corazón (PAN-PRI-PRD)'"); j = s.index("    ['Movimiento Ciudadano'")
T['src/js/05-mapa.js'] = s[:i] + f"    ['PAN', x.fyc, '{AZUL}'],\n    ['PRI', x.pri, '#c8102e'],\n" + s[j:]
rep('js/05-mapa.js', "['Morena', x.mo, '#a1252b']", "['Morena', x.mo, '#8a1538', 'Incluye votos combinados Morena-PVEM']"); rep('js/05-mapa.js', "['PT', x.pt, '#d4242b']", "['PT', x.pt, '#e0a800']")
rep('js/01-datos.js', "PT: { c: '#d52b1e'", "PT: { c: '#e0a800'"); rep('js/08-recorridos.js', '#c62828', '#e0a800'); rep('js/08-recorridos.js', '2024: FyC ', '2024: PAN ')
rep('js/06-mapa-capas.js', "chip(CAT[q].c, q + ' ' + n[q])", "chip(CAT[q].c, CAT[q].s + ' ' + n[q])")
s = T['src/js/16-dia-d.js']; i = s.index('const DDP0 = ['); j = s.index('if (!S.dd.cfg.p)')
T['src/js/16-dia-d.js'] = s[:i] + """const DDP0 = [
  ['PAN', 'PAN', 'd'],
  ['MC', 'Movimiento Ciudadano', 'c'],
  ['MOR', 'Morena', 'm'],
  ['PVEM', 'PVEM', 'm'],
  ['PT', 'PT', 'm'],
  ['CO', 'Combinaciones de Morena y aliados', 'm'],
  ['PRI', 'PRI', 'r'],
  ['OT', 'Otros partidos e independientes', 'x'],
  ['NR', 'Candidatos no registrados', 'x'],
  ['NU', 'Votos nulos', 'x'],
];
""" + s[j:]
D = 'js/16-dia-d.js'
rep(D, f"d: ['David (coalición)', '{AZUL}'],", f"d: ['Eduardo (PAN)', '{AZUL}'],"); rep(D, "  c: ['MC', '#f08a1d'],", "  c: ['MC', '#f08a1d'],\n  r: ['PRI', '#c8102e'],")
rep(D, "['d', 'm', 'c', 'x']", "['d', 'm', 'c', 'r', 'x']", 3); rep(D, '{ d: 0, m: 0, c: 0, x: 0 }', '{ d: 0, m: 0, c: 0, r: 0, x: 0 }', 2)
T['src/' + D], k = re.subn(r"\['d', 'm', 'c'\]", "['d', 'm', 'c', 'r']", T['src/' + D]); assert k >= 2, k
T['src/' + D], k = re.subn(r'Math\.max\((\w+(?:\.sr)?)\.b\.m, \1\.b\.c\)', r'Math.max(\1.b.m, \1.b.c, \1.b.r)', T['src/' + D]); assert k >= 7, k
rep(D, "        b.c +\n        ' · Otros/nulos '", "        b.c +\n        ' · PRI ' +\n        b.r +\n        ' · Otros/nulos '"); rep(D, "        fmt(r.b.c) +\n        ' · Otros/nulos '", "        fmt(r.b.c) +\n        ' · PRI ' +\n        fmt(r.b.r) +\n        ' · Otros/nulos '")
rep(D, 'a.sr.b.d - a.sr.b.m - (b.sr.b.d - b.sr.b.m)', 'a.sr.b.d - Math.max(a.sr.b.m, a.sr.b.c, a.sr.b.r) - (b.sr.b.d - Math.max(b.sr.b.m, b.sr.b.c, b.sr.b.r))')
for f in F: T[f] = re.sub(r'\bDavid\b', 'Eduardo', T[f])

# ---------- 6. territorio ----------
rep('js/10-agenda.js', ", Monterrey, N.L.'", ", Allende, N.L.'"); rep('js/10-agenda.js', 'vecinos de Topo Chico', 'vecinos de Los Sabinos')
rep('js/11-gestorias.js', "'Servicios Públicos (Monterrey)'", "'Servicios Públicos (Allende)'"); rep('js/11-gestorias.js', 'Ej. 072-12345', 'Ej. 12345'); rep('js/20-primera-vez.js', "'072-' + (41000", "'EJ-' + (41000")
todo('343 casillas', '51 casillas'); todo('Distrito 02', 'Allende 2027')
for f in F:
    if f.endswith('.js') or f.endswith('.html'):
        T[f] = re.sub(r"(?<=[a-z]_)DL02", 'ALLENDE2027', T[f]).replace('DL02', 'ALLENDE 2027').replace('-100.35', '-100.02').replace('25.74', '25.29')
M = 'js/05-mapa.js'  # Allende mide 182 km2: el mapa se aleja más y numera las secciones desde la vista completa
rep(M, 'let view = {', '/* zoom mínimo: cabe el municipio completo */\nvar ZMIN = 9.5;\nlet view = {'); rep(M, 'z: 13 };', 'z: 11.5 };'); rep(M, 'Math.max(11, Math.min(19, Math.round(view.z)))', 'Math.max(9, Math.min(19, Math.round(view.z)))')
rep(M, 'Math.max(11, Math.min(19.5', 'Math.max(ZMIN, Math.min(19.5', 2); rep(M, 'z >= 11; z -= 0.25', 'z >= ZMIN; z -= 0.25'); rep(M, 'Math.max(11, view.z - 1)', 'Math.max(ZMIN, view.z - 1)')
rep(M, 'if (view.z >= 13.3) {\n    const fs = Math.round(Math.min(13, 9 + (view.z - 13.3) * 1.8));', 'if (view.z >= 9.5) {\n    const fs = Math.round(Math.max(10, Math.min(14, 10 + (view.z - 10.5) * 1.2)));'); rep(M, 'secSub && view.z >= 13.9', 'secSub && view.z >= 12.4')
rep(M, 'calles OSM guardadas', 'calles INE guardadas')

# ---------- 7. fiscalización: SIF y gastos SOLO candidato (C1) y administradores (C2) ----------
Z = 'js/17-fiscalizacion.js'
rep(Z, 'tope: 1503662.51', 'tope: 0'); rep(Z, 'El tope de 2024 para el Distrito 2 fue de $1,503,662.51; actualízalo en Ajustes cuando salga el de 2027.', 'Captura en Ajustes el tope 2027 para el Ayuntamiento de Allende cuando lo apruebe el IEEPCNL.')
rep(Z, '2024, Distrito 2: $1,503,662.51 (acuerdo IEEPCNL/CG/102/2023). Pon el de 2027 cuando el IEEPCNL lo apruebe.', 'Pon el tope 2027 del Ayuntamiento de Allende cuando lo apruebe el IEEPCNL.')
U = 'js/04-usuarios.js'
rep(U, "  ['gastos', 'Gastos y tope (fiscalización)'],\n", ''); rep(U, 'function can(p) {\n', "function can(p) {\n  if (p === 'gastos') return fzBoss(); /* no se puede prestar a otro nivel */\n")
rep(U, '  if (!u) return !S.users.some((x) => x.on && x.pin);\n  return u.rol', '  return !!u && (u.rol')
rep(U, "return !!u && (u.rol === 'c1' || u.rol === 'c2';", "return !!u && (u.rol === 'c1' || u.rol === 'c2');")
rep(U, "PRULES.push(['.fzhoy', () => fzBoss()]);", "PRULES.push(['.fzhoy', () => fzBoss()]);\n/* el respaldo completo incluye los gastos */\nPRULES.push(['#bx', () => fzBoss()]);")
rep('js/08-recorridos.js', '  parte2: {\n    if (cur) break parte2;\n    const A = fzAlerts()', '  parte2: {\n    if (cur) break parte2;\n    const A = fzBoss() ? fzAlerts() : []')
rep('js/16-dia-d.js', "Regístralos como gasto de campaña en Agenda → Gastos.", 'El candidato o un administrador los registra como gasto de campaña.')
rep('js/18-mas.js', '<div class="card"><b>Privacidad</b>', '<div class="card"><b>Regla de oro</b>: las gestorías se atienden igual a todos. Nunca se condicionan al voto ni se pregunta por quién va a votar la persona.</div><div class="card"><b>WhatsApp</b>: la app solo abre el mensaje ya escrito; siempre lo manda una persona, uno por uno.</div><div class="card"><b>Privacidad</b>')

# ---------- 8. propuestas: borrador editable, sin cifras sin fuente ----------
s = T['src/js/15-asistente.js']; i = s.index('const PROP0 = ['); j = s.index('if (!S.props)')
T['src/js/15-asistente.js'] = s[:i] + """const PROP0 = [
  {
    id: 'serv',
    ico: '💡',
    t: 'Servicios que sí llegan',
    f: 'BORRADOR: lámpara reportada, lámpara reparada; bache reportado, bache tapado. Con folio y fecha.',
    p: 'BORRADOR para editar: describe aquí, con datos verificados, el problema de alumbrado, baches y basura en las colonias y comunidades de Allende.',
    b: [
      'Reporte con folio y tiempo máximo de atención para alumbrado, baches y basura.',
      'Mapa público de reportes atendidos y pendientes por colonia y comunidad.',
      'Cuadrillas por zona: Centro, Norte, Sur y Oriente.',
    ],
    c: 'BORRADOR: son servicios públicos a cargo del Ayuntamiento.',
    cats: ['Alumbrado', 'Basura', 'Pavimento'],
  },
  {
    id: 'agua',
    ico: '💧',
    t: 'Agua y drenaje en cada comunidad',
    f: 'BORRADOR: que ninguna comunidad se quede sin agua sin aviso ni pipa.',
    p: 'BORRADOR para editar: problema del agua y drenaje en Allende, con fuente.',
    b: [
      'Aviso previo de cortes por colonia y apoyo con pipas.',
      'Gestión ante Agua y Drenaje de Monterrey de las obras pendientes del municipio.',
      'Atención especial a las comunidades rurales.',
    ],
    c: 'BORRADOR: coordinación del Ayuntamiento con Agua y Drenaje de Monterrey.',
    cats: ['Agua', 'Drenaje'],
  },
  {
    id: 'cerca',
    ico: '🤝',
    t: 'Presidencia en tu colonia',
    f: 'BORRADOR: un sábado al mes en tu zona, y cada gestoría con folio y respuesta.',
    p: 'En 2024 votó el 53% de la lista nominal de Allende (16,628 de 31,211 electores): casi la mitad no fue a votar.',
    b: [
      'Módulo de atención itinerante: un sábado al mes en cada una de las 4 zonas del municipio.',
      'Cada gestoría con folio y respuesta en un máximo de 30 días, sin importar por quién votó la persona.',
      'Informe público cada 3 meses por colonia y comunidad: qué se pidió y qué se resolvió.',
    ],
    c: 'BORRADOR: compromiso que se opera desde la Presidencia Municipal.',
    cats: null,
  },
];
""" + s[j:]
for f in F:
    if f != 'build.py': T[f] = T[f].replace('Distrito', 'Municipio').replace('distrito', 'municipio')

# ---------- 9. build.py ----------
B = 'build.py'
rep(B, 'Arma la app DL02', 'Arma la app ALLENDE 2027'); rep(B, 'datos del distrito', 'datos del municipio')
T[B], k = re.subn(r"zonas = \['Poniente.*?\]\n", "zonas = [z['name'] for z in O['zones']]\n", T[B]); assert k == 1
rep(B, "'ot': res[s]['Otros (ESO/PL/PES/PJ)'], 'nu': res[s]['nulos'] + res[s]['noreg']", "'ot': res[s]['Otros'], 'nu': res[s]['nulos_nr']"); rep(B, 'def cols(s, n=5)', 'def cols(s, n=10)')
rep(B, "{'name': 'DL02', 'short_name': 'DL02'", "{'name': 'ALLENDE 2027', 'short_name': 'ALLENDE 27'")
s = T[B]; i = s.index('            try: f = ImageFont'); j = s.index("            im.save(SITIO")
T[B] = s[:i] + f"""            F = lambda k: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(sz * k))
            d.rectangle([0, sz * .77, sz, sz * .8], fill='white'); d.rectangle([0, sz * .8, sz, sz], fill='{CELESTE}')
            for t, ft, y in (('ALLENDE', F(.165), sz * .2), ('2027', F(.25), sz * .4)):
                w = d.textlength(t, font=ft); d.text(((sz - w) / 2, y), t, font=ft, fill='white')
""" + s[j:]
for f in F: open(f, 'w', encoding='utf-8').write(T[f])
malo = r'(?i)david|dl02(?!_)|mitras|topo chico|peña|diputad|fuerza y coraz|distrito|1503662|santiago|stgo|jorg'
for f in F:
    for n, l in enumerate(T[f].split('\n'), 1):
        m = re.search(malo, l)
        if m: print('REVISAR', f, n, l[max(0, m.start() - 40):m.end() + 40].strip())
