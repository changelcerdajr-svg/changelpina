# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 24.2 de 28 | corridas: 586
- Capital inicial: $1,000.00 | valor actual: $1,024.77 | P&L: $+24.77 (+2.48%)
- Efectivo libre: $424.12 | en ordenes abiertas: $364.59 (7) | en posiciones: $259.45 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 935 colocadas, 202 llenadas, 502 tocadas sin llenarse (sorteo 30%), 224 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 60 | 98.99c | 100.00% | 94.0-100.0% | +1.01 pts | $+30.89 | 0.28 |
| deportes_previo | 79 | 98.13c | 98.63% | 93.2-99.8% | +0.50 pts | $+19.17 | 0.33 |
| otros_cierre | 44 | 98.94c | 100.00% | 92.0-100.0% | +1.06 pts | $+23.66 | 0.81 |
| post_fin_95_97 | 14 | 95.96c | 92.56% | 68.5-98.7% | -3.40 pts | $-25.57 | 0.42 |
| TOTAL | 197 | 98.42c | 98.91% | 96.4-99.7% | +0.50 pts | $+48.15 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.04 | 99.6c | 99.8c | otros_cierre |  | Will the next Claude Opus model (5.6+) be released on December 5, 2026? |
| $51.78 | 99.3c | 99.3c | cripto_cierre |  | Will Ethereum reach $1,600 on December 5? |
| $52.15 | 98.2c | 63.5c | deportes_previo |  | Spread: FK Kharkiv (-3.5) |
| $52.15 | 99.3c | 99.3c | otros_cierre |  | Will "Violent Night 2" Opening Weekend Box Office be between 10m and 12m? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10297 | abiertas: 350 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2792 | 98.71c | 98.96% | +0.25 pts | -0.13 a +0.62 | 29 |
| cripto_cierre | tocadas | 1890 | 98.53c | 98.47% | -0.07 pts | -0.62 a +0.48 | 29 |
| deportes_previo | todas | 5602 | 98.31c | 98.47% | +0.16 pts | -0.15 a +0.47 | 95 |
| deportes_previo | tocadas | 4568 | 98.27c | 98.31% | +0.05 pts | -0.31 a +0.41 | 86 |
| otros_cierre | todas | 1731 | 98.90c | 99.54% | +0.63 pts | +0.31 a +0.96 | 8 |
| otros_cierre | tocadas | 1090 | 98.72c | 99.27% | +0.55 pts | +0.04 a +1.05 | 8 |
| post_fin_95_97 | todas | 172 | 95.87c | 93.60% | -2.27 pts | -5.94 a +1.40 | 11 |
| post_fin_95_97 | tocadas | 148 | 95.91c | 92.57% | -3.34 pts | -7.58 a +0.90 | 11 |
| TOTAL | todas | 10297 | 98.48c | 98.70% | +0.22 pts | +0.01 a +0.44 | 143 |
| TOTAL | tocadas | 7696 | 98.35c | 98.38% | +0.02 pts | -0.25 a +0.30 | 134 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.3c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $52,000 on December 3?
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | CD Atlético Paso vs. Sevilla FC: O/U 8.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | Anthropic vs OpenAI - greater valuation growth November 2026

## Veredicto

Aun no hay veredicto: van 197 operaciones cerradas en 24.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
