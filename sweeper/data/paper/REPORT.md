# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 44.6 de 28 | corridas: 1106
- Dias efectivos (con datos para ver llenados): 26.2 de 28.0
- Capital inicial: $1,000.00 | valor actual: $1,078.78 | P&L: $+78.78 (+7.88%)
- Efectivo libre: $1,078.78 | en ordenes abiertas: $0.00 (0) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1069 colocadas, 233 llenadas, 561 tocadas sin llenarse (sorteo 30%), 275 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 76 | 98.97c | 100.00% | 95.2-100.0% | +1.03 pts | $+40.28 | 0.28 |
| deportes_previo | 90 | 98.11c | 98.81% | 94.0-99.8% | +0.70 pts | $+30.81 | 0.44 |
| otros_cierre | 50 | 98.93c | 100.00% | 92.9-100.0% | +1.07 pts | $+27.22 | 0.77 |
| post_fin_95_97 | 17 | 96.02c | 93.89% | 73.0-99.0% | -2.13 pts | $-19.52 | 0.43 |
| TOTAL | 233 | 98.42c | 99.09% | 96.9-99.8% | +0.67 pts | $+78.78 | 0.46 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 12174 | sin dato: 0 | abiertas: 4 | abiertas mas de 7 dias despues de su fecha de fin: 4
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3348 | 149 | 98.68c | 99.13% | +0.45 pts | -0.12 a +1.02 | 29 |
| cripto_cierre | tocadas | 2291 | 112 | 98.51c | 98.73% | +0.23 pts | -0.61 a +1.06 | 29 |
| deportes_previo | todas | 6583 | 453 | 98.31c | 98.43% | +0.12 pts | -0.25 a +0.49 | 118 |
| deportes_previo | tocadas | 5428 | 448 | 98.27c | 98.31% | +0.05 pts | -0.37 a +0.46 | 103 |
| otros_cierre | todas | 2052 | 109 | 98.92c | 99.56% | +0.64 pts | +0.21 a +1.07 | 9 |
| otros_cierre | tocadas | 1226 | 97 | 98.72c | 99.27% | +0.55 pts | -0.18 a +1.28 | 9 |
| post_fin_95_97 | todas | 191 | 65 | 95.89c | 94.24% | -1.65 pts | -6.79 a +3.49 | 11 |
| post_fin_95_97 | tocadas | 164 | 64 | 95.93c | 93.29% | -2.63 pts | -8.52 a +3.25 | 11 |
| TOTAL | todas | 12174 | 728 | 98.48c | 98.75% | +0.27 pts | -0.02 a +0.56 | 167 |
| TOTAL | tocadas | 9109 | 675 | 98.35c | 98.46% | +0.11 pts | -0.25 a +0.47 | 152 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-3.5)
- 99.3c -> pago 0.0 | cripto_cierre | Will Bitcoin dip to $52,000 on December 3?
- 99.2c -> pago 0.0 | deportes_previo | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 99.0c -> pago 0.0 | deportes_previo | CD Atlético Paso vs. Sevilla FC: O/U 8.5
- 99.0c -> pago 0.0 | deportes_previo | Anthropic vs OpenAI - greater valuation growth November 2026

## Veredicto

**Sin ventaja**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -1.23 pts (IC95 -2.14 a -0.32; n=1969, 964 eventos, 64 perdidas)
- Conservadora: -1.34 pts (IC95 -2.31 a -0.37; n=1835, 919 eventos, 62 perdidas)
