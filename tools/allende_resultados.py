"""Ayuntamiento 2024 de Allende por sección (archivo IEEPCNL del 10/06/2024) -> out/dl02_resultados.json y out/org_casillas.json.
En Allende cada partido fue por su lado, salvo Morena-PVEM; el voto combinado de esa coalición se suma a Morena."""
import collections, json, openpyxl
OUT = '../out/'; MUN = 4
secs = json.load(open(OUT + 'dl02_data.json'))['secciones']
ws = openpyxl.load_workbook('../res/NL_AYUN_2024.xlsx', read_only=True).worksheets[0]
rows = ws.iter_rows(values_only=True)
for r in rows:
    if r and str(r[0]).strip() == 'CLAVE_CASILLA': idx = {str(c).strip(): i for i, c in enumerate(r) if c}; break
P = ['PAN', 'PRI', 'PRD', 'PVEM', 'PT', 'MC', 'MORENA', 'VIDA', 'ESO', 'PL', 'PES', 'PJ', 'CAND_IND_1', 'C_PAN_PRI_PRD', 'C_PAN_PRI', 'C_PAN_PRD', 'C_PRI_PRD', 'C_PVEM_MORENA', 'NO_REGISTRADAS', 'NULOS', 'TOTAL_VOTOS_CALCULADO', 'LISTA_NOMINAL']
agg = {s: collections.Counter() for s in secs}; cas = {s: [] for s in secs}
for r in rows:
    if not r or r[idx['ID_MUNICIPIO']] != MUN: continue
    if r[idx['SECCION']] not in agg: print('sin sección (voto anticipado):', r[idx['TOTAL_VOTOS_CALCULADO']], 'voto'); continue
    s = r[idx['SECCION']]; t = r[idx['TIPO_CASILLA']]; n = int(r[idx['ID_CASILLA']]); e = int(r[idx['EXT_CONTIGUA']] or 0)
    cas[s].append((t, n, e))
    assert r[idx['CONTABILIZADA']] == 1
    for p in P: agg[s][p] += int(r[idx[p]] or 0)
T = []
for s, a in agg.items():
    assert not any(a[k] for k in ('C_PAN_PRI_PRD', 'C_PAN_PRI', 'C_PAN_PRD', 'C_PRI_PRD', 'PRD', 'CAND_IND_1'))
    v = {'PAN': a['PAN'], 'PRI': a['PRI'], 'MC': a['MC'], 'Morena': a['MORENA'] + a['C_PVEM_MORENA'], 'PVEM': a['PVEM'], 'PT': a['PT'], 'VIDA': a['VIDA'], 'Otros': a['ESO'] + a['PL'] + a['PES'] + a['PJ']}
    nu = a['NULOS'] + a['NO_REGISTRADAS']; tot = a['TOTAL_VOTOS_CALCULADO']; assert sum(v.values()) + nu == tot, (s, v, nu, tot)
    T.append({'seccion': s, **v, 'nulos_nr': nu, 'total': tot, 'ln': a['LISTA_NOMINAL'], 'participacion': round(100 * tot / a['LISTA_NOMINAL'], 1), 'casillas': len(cas[s])})
json.dump({'table': T}, open(OUT + 'dl02_resultados.json', 'w'), ensure_ascii=False)
json.dump(cas, open(OUT + 'org_casillas.json', 'w'))
for t in T: print(t)
print({k: sum(t[k] for t in T) for k in T[0] if k not in ('seccion', 'participacion')})
print(collections.Counter(c[0] for L in cas.values() for c in L), {s: L for s, L in cas.items() if any(c[0] not in 'BC' for c in L)})
