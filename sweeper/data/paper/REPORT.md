# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 25.8 de 28 | corridas: 628
- Capital inicial: $1,000.00 | valor actual: $1,051.93 | P&L: $+51.93 (+5.19%)
- Efectivo libre: $427.10 | en ordenes abiertas: $262.90 (5) | en posiciones: $366.32 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 982 colocadas, 211 llenadas, 523 tocadas sin llenarse (sorteo 30%), 243 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 62 | 98.98c | 100.00% | 94.2-100.0% | +1.02 pts | $+32.33 | 0.28 |
| deportes_previo | 82 | 98.10c | 98.68% | 93.4-99.8% | +0.58 pts | $+23.19 | 0.33 |
| otros_cierre | 45 | 98.96c | 100.00% | 92.1-100.0% | +1.04 pts | $+23.86 | 0.81 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 204 | 98.40c | 98.95% | 96.5-99.7% | +0.56 pts | $+56.33 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.15 | 99.3c | 99.3c | otros_cierre |  | Will "Violent Night 2" Opening Weekend Box Office be between 10m and 12m? |
| $52.56 | 99.3c | 99.6c | deportes_previo |  | Southern Virginia Knights vs. Western Carolina Catamounts |
| $52.56 | 99.1c | 99.4c | deportes_previo |  | Chicago State Cougars vs. Illinois Fighting Illini (W) |
| $52.57 | 99.8c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,100 on December 7? |
| $52.57 | 99.3c | 99.9c | cripto_cierre |  | Will the price of Bitcoin be between $54,000 and $56,000 on December 7? |
| $52.58 | 99.0c | 99.0c | cripto_cierre |  | Will the price of Bitcoin be less than $50,000 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 10933 | abiertas: 461 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2970 | 98.71c | 99.02% | +0.32 pts | -0.03 a +0.67 | 29 |
| cripto_cierre | tocadas | 2029 | 98.53c | 98.57% | +0.04 pts | -0.47 a +0.55 | 29 |
| deportes_previo | todas | 6027 | 98.31c | 98.48% | +0.17 pts | -0.13 a +0.47 | 101 |
| deportes_previo | tocadas | 4939 | 98.27c | 98.34% | +0.07 pts | -0.27 a +0.42 | 91 |
| otros_cierre | todas | 1752 | 98.90c | 99.54% | +0.64 pts | +0.32 a +0.96 | 8 |
| otros_cierre | tocadas | 1106 | 98.72c | 99.28% | +0.55 pts | +0.05 a +1.05 | 8 |
| post_fin_95_97 | todas | 184 | 95.88c | 94.02% | -1.85 pts | -5.29 a +1.58 | 11 |
| post_fin_95_97 | tocadas | 157 | 95.91c | 92.99% | -2.92 pts | -6.92 a +1.09 | 11 |
| TOTAL | todas | 10933 | 98.47c | 98.72% | +0.25 pts | +0.05 a +0.46 | 149 |
| TOTAL | tocadas | 8231 | 98.35c | 98.42% | +0.07 pts | -0.19 a +0.34 | 139 |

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

Aun no hay veredicto: van 204 operaciones cerradas en 25.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
