# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 24.6 de 28 | corridas: 595
- Capital inicial: $1,000.00 | valor actual: $1,034.27 | P&L: $+34.27 (+3.43%)
- Efectivo libre: $427.55 | en ordenes abiertas: $311.32 (6) | en posiciones: $312.36 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 945 colocadas, 206 llenadas, 504 tocadas sin llenarse (sorteo 30%), 229 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 61 | 99.00c | 100.00% | 94.1-100.0% | +1.00 pts | $+31.26 | 0.28 |
| deportes_previo | 79 | 98.13c | 98.63% | 93.2-99.8% | +0.50 pts | $+19.17 | 0.33 |
| otros_cierre | 45 | 98.96c | 100.00% | 92.1-100.0% | +1.04 pts | $+23.86 | 0.81 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 200 | 98.41c | 98.93% | 96.4-99.7% | +0.52 pts | $+51.24 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.15 | 98.2c | 97.5c | deportes_previo |  | Spread: FK Kharkiv (-3.5) |
| $52.14 | 97.3c | 97.3c | deportes_previo |  | Spread: Torino FC (-2.5) |
| $52.15 | 99.3c | 99.3c | otros_cierre |  | Will "Violent Night 2" Opening Weekend Box Office be between 10m and 12m? |
| $52.30 | 97.0c | 75.5c | deportes_previo |  | Spread: Zalaegerszeg TE (-3.5) |
| $52.30 | 98.0c | 98.0c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 6? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10378 | abiertas: 575 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2817 | 98.71c | 98.97% | +0.26 pts | -0.11 a +0.63 | 29 |
| cripto_cierre | tocadas | 1914 | 98.53c | 98.48% | -0.05 pts | -0.59 a +0.50 | 29 |
| deportes_previo | todas | 5652 | 98.31c | 98.49% | +0.17 pts | -0.13 a +0.48 | 95 |
| deportes_previo | tocadas | 4607 | 98.27c | 98.33% | +0.06 pts | -0.30 a +0.42 | 86 |
| otros_cierre | todas | 1735 | 98.90c | 99.54% | +0.64 pts | +0.32 a +0.96 | 8 |
| otros_cierre | tocadas | 1092 | 98.72c | 99.27% | +0.55 pts | +0.04 a +1.05 | 8 |
| post_fin_95_97 | todas | 174 | 95.88c | 93.68% | -2.20 pts | -5.83 a +1.42 | 11 |
| post_fin_95_97 | tocadas | 150 | 95.92c | 92.67% | -3.25 pts | -7.44 a +0.94 | 11 |
| TOTAL | todas | 10378 | 98.48c | 98.71% | +0.24 pts | +0.02 a +0.45 | 143 |
| TOTAL | tocadas | 7763 | 98.35c | 98.39% | +0.04 pts | -0.23 a +0.31 | 134 |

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

Aun no hay veredicto: van 200 operaciones cerradas en 24.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
