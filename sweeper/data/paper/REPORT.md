# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 22.2 de 28 | corridas: 532
- Capital inicial: $1,000.00 | valor actual: $1,036.20 | P&L: $+36.20 (+3.62%)
- Efectivo libre: $363.87 | en ordenes abiertas: $414.33 (8) | en posiciones: $257.04 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 852 colocadas, 187 llenadas, 458 tocadas sin llenarse (sorteo 30%), 199 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 54 | 99.04c | 100.00% | 93.4-100.0% | +0.96 pts | $+26.51 | 0.28 |
| deportes_previo | 75 | 98.12c | 98.55% | 92.8-99.8% | +0.43 pts | $+15.58 | 0.33 |
| otros_cierre | 39 | 98.98c | 100.00% | 91.0-100.0% | +1.02 pts | $+20.54 | 0.70 |
| post_fin_95_97 | 13 | 95.91c | 91.99% | 66.7-98.6% | -3.92 pts | $-27.39 | 0.41 |
| TOTAL | 181 | 98.42c | 98.82% | 96.1-99.7% | +0.40 pts | $+35.24 | 0.40 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $7.39 | 98.8c | 99.7c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $47.19 | 98.6c | 99.9c | otros_cierre |  | Will Jensen Huang say "Blackwell" during his GTC Washington, D.C. keynote? |
| $47.67 | 98.4c | 99.5c | otros_cierre |  | Will Jensen Huang say "Colette" or "Kress" during his GTC Washington, D.C. keyno |
| $51.32 | 99.5c | 99.0c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $51.71 | 96.6c | 96.6c | post_fin_95_97 |  | Will the highest temperature in Miami be between 82-83°F on December 3? |
| $51.76 | 99.6c | 99.7c | cripto_cierre |  | Will Bitcoin reach $64,000 on December 3? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9157 | abiertas: 377 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2553 | 98.73c | 99.33% | +0.61 pts | +0.29 a +0.92 | 17 |
| cripto_cierre | tocadas | 1707 | 98.54c | 99.00% | +0.46 pts | -0.01 a +0.93 | 17 |
| deportes_previo | todas | 4890 | 98.29c | 98.37% | +0.08 pts | -0.26 a +0.43 | 89 |
| deportes_previo | tocadas | 4049 | 98.26c | 98.22% | -0.04 pts | -0.43 a +0.35 | 81 |
| otros_cierre | todas | 1557 | 98.92c | 99.49% | +0.57 pts | +0.21 a +0.92 | 8 |
| otros_cierre | tocadas | 970 | 98.73c | 99.18% | +0.44 pts | -0.13 a +1.01 | 8 |
| post_fin_95_97 | todas | 157 | 95.86c | 92.99% | -2.87 pts | -6.88 a +1.14 | 11 |
| post_fin_95_97 | tocadas | 138 | 95.89c | 92.03% | -3.86 pts | -8.40 a +0.67 | 11 |
| TOTAL | todas | 9157 | 98.48c | 98.74% | +0.26 pts | +0.04 a +0.48 | 125 |
| TOTAL | tocadas | 6864 | 98.35c | 98.43% | +0.08 pts | -0.21 a +0.36 | 117 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | CD Atlético Paso vs. Sevilla FC: O/U 8.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | Anthropic vs OpenAI - greater valuation growth November 2026
- 98.9c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on November 19?

## Veredicto

Aun no hay veredicto: van 181 operaciones cerradas en 22.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
