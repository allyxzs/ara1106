<p align="center"><img src="assets/demo.gif" alt="ARA 1106 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1106 logo" width="120"></p>

# ARA 1106 — Guía de Alimentación Consciente

**Un mercado nocturno terracota de puestos de alimentos — mira el equilibrio de tu plato en lenguaje sencillo, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1106/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1106 · Guía de Alimentación Consciente orienta en lenguaje sencillo sobre alimentación consciente (familia ARA 11xx). Dale alimentos — nombre, categoría (vegetable, fruit, protein, grain, dairy, drink, snack), nivel de procesamiento (minimal, processed, ultra) y, opcionalmente, color, rico en fibra y saciante — y muestra el equilibrio del plato: diversidad de categorías y colores, participación por nivel de procesamiento, una ficha en lenguaje sencillo por alimento, cambios amables sugeridos como códigos/opciones (nunca prescripciones), resumen y próximos pasos de observación.

- Fichas-puesto clicables con toldos a rayas y ficha de detalle (cuadrícula principal)
- Barra de mezcla de procesamiento, números grandes, panel oscuro premium con cristal
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión con alimentos ficticios fijos (2026-12-17)

## Interfaz

![ARA 1106](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Python 3, standard library only. No external dependencies.

```bash
./bin/ara1106 demo
./bin/ara1106 demo --lang pt
./bin/ara1106 guide exemplo/alimentos.json
./bin/ara1106 guide exemplo/alimentos.json --json --lang es
./bin/ara1106 grafico assets/grafico.svg
./bin/ara1106 serve   # http://127.0.0.1:11060
./bin/ara1106 --version
make check
```

## Demo determinista

```text
ARA 1106 — Guía de Alimentación Consciente (demo, 2026-12-17)
Equilibrio del plato: 10 alimentos en 7 de 7 grupos y 10 colores; 60.0% mínimamente procesados, 20.0% ultraprocesados.
```

## Ejemplo de entrada

Ver [`exemplo/alimentos.json`](exemplo/alimentos.json) — datos ficticios y fijos, totalmente sin conexión. Cada alimento es `{"name", "category", "processing", "color"?, "fiberRich"?, "satiating"?}`; categorías o procesamientos no válidos devuelven un error claro (HTTP 400 en la API).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1106","porta":11060}` |
| GET | `/api/demo?lang=en\|pt\|es` | guía de la demo determinista |
| POST | `/api/guide` | analiza `{"foods":[...], "lang":"es"}` (también acepta `alimentos`) |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1:11060`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Solo información general. **No sustituye a un profesional de la salud o la nutrición**, no hace diagnósticos, no prescribe dietas y no fija metas calóricas. Las necesidades individuales varían; si los síntomas persisten, busca a un profesional. Los cambios sugeridos son opciones para explorar, nunca órdenes.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
