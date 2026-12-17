<p align="center"><img src="assets/demo.gif" alt="ARA 1106 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1106 logo" width="120"></p>

# ARA 1106 — Guia de Alimentação Consciente

**Um mercado noturno terracota de bancas de alimentos — veja o equilíbrio do seu prato em linguagem simples, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1106/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1106 · Guia de Alimentação Consciente orienta com linguagem simples sobre alimentação consciente (família ARA 11xx). Informe alimentos — nome, categoria (vegetable, fruit, protein, grain, dairy, drink, snack), nível de processamento (minimal, processed, ultra) e, opcionalmente, cor, rico em fibras e saciante — e ele mostra o equilíbrio do prato: diversidade de categorias e cores, participação por nível de processamento, um cartão em linguagem simples por alimento, trocas gentis sugeridas como códigos/opções (nunca prescrição), resumo e próximos passos de observação.

- Cartões-banca clicáveis com toldos listrados e cartão de detalhe (grade-herói)
- Barra de mistura de processamento, números grandes, dashboard escuro premium com vidro
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline com alimentos fictícios fixos (2026-12-17)

## Interface

![ARA 1106](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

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

## Demo determinística

```text
ARA 1106 — Guia de Alimentação Consciente (demo, 2026-12-17)
Equilíbrio do prato: 10 alimentos em 7 de 7 grupos e 10 cores; 60.0% minimamente processados, 20.0% ultraprocessados.
```

## Exemplo de entrada

Veja [`exemplo/alimentos.json`](exemplo/alimentos.json) — dados fictícios e fixos, totalmente offline. Cada alimento é `{"name", "category", "processing", "color"?, "fiberRich"?, "satiating"?}`; categorias ou processamentos inválidos retornam erro claro (HTTP 400 na API).

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1106","porta":11060}` |
| GET | `/api/demo?lang=en\|pt\|es` | guia da demo determinística |
| POST | `/api/guide` | analisa `{"foods":[...], "lang":"pt"}` (aceita também `alimentos`) |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1:11060`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Apenas informação geral. **Não substitui profissional de saúde ou nutrição**, não faz diagnóstico, não prescreve dieta e não define metas calóricas. As necessidades individuais variam; se os sintomas persistirem, procure um profissional. As trocas sugeridas são opções para explorar, nunca ordens.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
