# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 22.7 de 28 | corridas: 546
- Capital inicial: $1,000.00 | valor actual: $1,035.70 | P&L: $+35.70 (+3.57%)
- Efectivo libre: $262.80 | en ordenes abiertas: $362.70 (7) | en posiciones: $413.30 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 874 colocadas, 194 llenadas, 469 tocadas sin llenarse (sorteo 30%), 204 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 55 | 99.05c | 100.00% | 93.5-100.0% | +0.95 pts | $+26.72 | 0.28 |
| deportes_previo | 75 | 98.12c | 98.55% | 92.8-99.8% | +0.43 pts | $+15.58 | 0.33 |
| otros_cierre | 42 | 98.96c | 100.00% | 91.6-100.0% | +1.04 pts | $+22.08 | 0.84 |
| post_fin_95_97 | 14 | 95.96c | 92.56% | 68.5-98.7% | -3.40 pts | $-25.57 | 0.42 |
| TOTAL | 186 | 98.42c | 98.85% | 96.2-99.7% | +0.43 pts | $+38.80 | 0.44 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $51.91 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 4? |
| $51.83 | 97.1c | 99.1c | cripto_cierre |  | Will the price of Bitcoin be between $56,000 and $58,000 on December 4? |
| $51.08 | 98.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $58,000 and $60,000 on December 4? |
| $51.87 | 97.9c | 98.2c | deportes_previo |  | Spread: Korona Kielce (-3.5) |
| $51.70 | 97.5c | 97.8c | deportes_previo |  | Spread: SCR Altach (-2.5) |
| $51.81 | 98.5c | 98.5c | otros_cierre |  | Will NVIDIA (NVDA) hit (HIGH) $176 Week of November 30 2026? |
| $51.76 | 98.6c | 98.6c | deportes_previo |  | Will Netflix (NFLX) finish week of November 30 above $10? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9278 | abiertas: 673 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2604 | 98.72c | 99.19% | +0.47 pts | +0.13 a +0.82 | 21 |
| cripto_cierre | tocadas | 1749 | 98.53c | 98.80% | +0.27 pts | -0.24 a +0.78 | 21 |
| deportes_previo | todas | 4919 | 98.29c | 98.38% | +0.09 pts | -0.25 a +0.43 | 89 |
| deportes_previo | tocadas | 4071 | 98.26c | 98.23% | -0.03 pts | -0.42 a +0.36 | 81 |
| otros_cierre | todas | 1595 | 98.91c | 99.50% | +0.59 pts | +0.24 a +0.94 | 8 |
| otros_cierre | tocadas | 994 | 98.73c | 99.20% | +0.47 pts | -0.09 a +1.03 | 8 |
| post_fin_95_97 | todas | 160 | 95.88c | 93.12% | -2.75 pts | -6.69 a +1.18 | 11 |
| post_fin_95_97 | tocadas | 140 | 95.90c | 92.14% | -3.76 pts | -8.23 a +0.71 | 11 |
| TOTAL | todas | 9278 | 98.48c | 98.71% | +0.24 pts | +0.01 a +0.46 | 129 |
| TOTAL | tocadas | 6954 | 98.35c | 98.39% | +0.04 pts | -0.25 a +0.33 | 121 |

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

Aun no hay veredicto: van 186 operaciones cerradas en 22.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
