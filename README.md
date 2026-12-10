# ALLENDE 2027 · app de campaña · Ayuntamiento de Allende, N.L. — rama `fuente`

Candidato: Eduardo Leal (PAN, sin coalición). Parte de la DL02 (`ruta-dl02`, rama `fuente`, 8 dic 2026).
La rama `main` es el sitio publicado (GitHub Pages); se copia de `out/site/`.

## Cómo se arma

    python3 build.py        # escribe out/site/

Datos (desde `tools/`, en este orden):

1. `allende_secciones.py` — 19 secciones (20 a 38), municipio 4, cartografía INE.
2. `allende_resultados.py` — Ayuntamiento 2024 por sección (`res/NL_AYUN_2024.xlsx`).
3. `allende_calles.py` — calles INE.
4. `allende_plan.py` — metas, 4 zonas y 102 turnos (5 abr–2 jun 2027).

Para traer cambios de la DL02: copiar su `src/` y `build.py`, correr `python3 tools/allende_patch.py` una vez y restaurar `src/js/00-mascota.js`.
Pruebas: `sim/run_all.sh` (Playwright). Hoja de Google: `tools/apps_script_allende2027.gs`.

## Meta: 9,819 votos

Por sección, lo mayor entre (a) la mitad más uno si vota el 60% de la lista nominal y (b) el voto del PAN 2024 más 5%.
Se cambia en `PART` y `CRECE` de `tools/allende_plan.py`.

## Pendiente

- Domicilios de casilla: `out/casillas_app.json` está vacío; las 51 casillas salen del conteo de 2024.
- Nombre de la mascota (en la app sale como "Asistente"). La imagen está en `arte/mascota.png`; se cambia con `tools/mk_mascota.py`.
- Tope de gastos 2027 (en 0) y propuestas (borrador).
- En turnos rurales los traslados entre comunidades se dibujan en línea recta y cuentan en los km.

## Reglas

- Las gestorías nunca se condicionan al voto.
- Nada de envíos automáticos por WhatsApp: la app abre el mensaje y lo manda una persona.
- Eventos SIF y gastos: solo candidato (C1) y administradores (C2).
- Datos del teléfono con claves propias (`allende27*`), separadas de DL02 y STGO.
