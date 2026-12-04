# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 22.4 de 28 | corridas: 536
- Capital inicial: $1,000.00 | valor actual: $1,038.27 | P&L: $+38.27 (+3.83%)
- Efectivo libre: $417.00 | en ordenes abiertas: $466.69 (9) | en posiciones: $153.57 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 857 colocadas, 187 llenadas, 459 tocadas sin llenarse (sorteo 30%), 202 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 55 | 99.05c | 100.00% | 93.5-100.0% | +0.95 pts | $+26.72 | 0.28 |
| deportes_previo | 75 | 98.12c | 98.55% | 92.8-99.8% | +0.43 pts | $+15.58 | 0.33 |
| otros_cierre | 39 | 98.98c | 100.00% | 91.0-100.0% | +1.02 pts | $+20.54 | 0.70 |
| post_fin_95_97 | 14 | 95.96c | 92.56% | 68.5-98.7% | -3.40 pts | $-25.57 | 0.42 |
| TOTAL | 183 | 98.42c | 98.83% | 96.1-99.7% | +0.41 pts | $+37.27 | 0.40 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $7.39 | 98.8c | 99.5c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $47.19 | 98.6c | 99.9c | otros_cierre |  | Will Jensen Huang say "Blackwell" during his GTC Washington, D.C. keynote? |
| $47.67 | 98.4c | 99.7c | otros_cierre |  | Will Jensen Huang say "Colette" or "Kress" during his GTC Washington, D.C. keyno |
| $51.32 | 99.5c | 99.0c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9226 | abiertas: 423 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2597 | 98.72c | 99.19% | +0.47 pts | +0.12 a +0.81 | 21 |
| cripto_cierre | tocadas | 1742 | 98.53c | 98.79% | +0.26 pts | -0.25 a +0.77 | 21 |
| deportes_previo | todas | 4910 | 98.29c | 98.38% | +0.09 pts | -0.25 a +0.43 | 89 |
| deportes_previo | tocadas | 4064 | 98.26c | 98.23% | -0.03 pts | -0.42 a +0.36 | 81 |
| otros_cierre | todas | 1560 | 98.92c | 99.49% | +0.57 pts | +0.21 a +0.92 | 8 |
| otros_cierre | tocadas | 971 | 98.73c | 99.18% | +0.44 pts | -0.13 a +1.01 | 8 |
| post_fin_95_97 | todas | 159 | 95.87c | 93.08% | -2.79 pts | -6.75 a +1.17 | 11 |
| post_fin_95_97 | tocadas | 139 | 95.90c | 92.09% | -3.81 pts | -8.32 a +0.69 | 11 |
| TOTAL | todas | 9226 | 98.48c | 98.70% | +0.23 pts | +0.00 a +0.45 | 129 |
| TOTAL | tocadas | 6916 | 98.35c | 98.38% | +0.03 pts | -0.26 a +0.32 | 121 |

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

Aun no hay veredicto: van 183 operaciones cerradas en 22.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
