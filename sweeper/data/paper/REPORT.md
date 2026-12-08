# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 26.3 de 28 | corridas: 641
- Capital inicial: $1,000.00 | valor actual: $1,054.96 | P&L: $+54.96 (+5.50%)
- Efectivo libre: $429.27 | en ordenes abiertas: $474.35 (9) | en posiciones: $156.70 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1001 colocadas, 215 llenadas, 530 tocadas sin llenarse (sorteo 30%), 247 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 66 | 98.99c | 100.00% | 94.5-100.0% | +1.01 pts | $+34.24 | 0.28 |
| deportes_previo | 84 | 98.13c | 98.72% | 93.6-99.8% | +0.59 pts | $+24.04 | 0.34 |
| otros_cierre | 47 | 98.95c | 100.00% | 92.4-100.0% | +1.05 pts | $+25.09 | 0.82 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 212 | 98.42c | 98.99% | 96.6-99.7% | +0.57 pts | $+60.31 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.63 | 97.5c | 97.0c | deportes_previo |  | Will Tory Horton score the first touchdown? |
| $52.74 | 99.8c | 99.8c | cripto_cierre |  | Will Ethereum reach $1,700 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11212 | abiertas: 305 | abiertas mas de 7 dias despues de su fecha de fin: 17

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3036 | 98.70c | 99.04% | +0.34 pts | -0.00 a +0.69 | 29 |
| cripto_cierre | tocadas | 2080 | 98.53c | 98.61% | +0.08 pts | -0.43 a +0.58 | 29 |
| deportes_previo | todas | 6127 | 98.31c | 98.47% | +0.17 pts | -0.13 a +0.46 | 103 |
| deportes_previo | tocadas | 5031 | 98.26c | 98.33% | +0.07 pts | -0.28 a +0.41 | 93 |
| otros_cierre | todas | 1864 | 98.91c | 99.52% | +0.61 pts | +0.30 a +0.93 | 9 |
| otros_cierre | tocadas | 1149 | 98.71c | 99.22% | +0.50 pts | -0.01 a +1.02 | 9 |
| post_fin_95_97 | todas | 185 | 95.87c | 94.05% | -1.82 pts | -5.24 a +1.60 | 11 |
| post_fin_95_97 | tocadas | 158 | 95.91c | 93.04% | -2.87 pts | -6.85 a +1.11 | 11 |
| TOTAL | todas | 11212 | 98.47c | 98.73% | +0.25 pts | +0.05 a +0.46 | 152 |
| TOTAL | tocadas | 8418 | 98.35c | 98.42% | +0.07 pts | -0.19 a +0.33 | 142 |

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

Aun no hay veredicto: van 212 operaciones cerradas en 26.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
