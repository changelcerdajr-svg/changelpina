# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 10.2 de 28 | corridas: 249
- Capital inicial: $1,000.00 | valor actual: $1,031.66 | P&L: $+31.66 (+3.17%)
- Efectivo libre: $418.73 | en ordenes abiertas: $357.65 (7) | en posiciones: $254.08 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 353 colocadas, 49 llenadas, 135 tocadas sin llenarse (sorteo 30%), 162 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 15 | 98.98c | 100.00% | 79.6-100.0% | +1.02 pts | $+7.87 | 0.19 |
| deportes_previo | 15 | 98.16c | 100.00% | 79.6-100.0% | +1.84 pts | $+14.32 | 0.27 |
| otros_cierre | 13 | 99.07c | 100.00% | 77.2-100.0% | +0.93 pts | $+6.18 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 44 | 98.66c | 100.00% | 92.0-100.0% | +1.34 pts | $+30.46 | 0.24 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.35 | 98.9c | 98.9c | otros_cierre |  | Will there be 3 earthquakes of 6.5 or above magnitude worldwide? |
| $51.43 | 98.7c | 99.6c | cripto_cierre |  | Will Ethereum reach $1,700 December 14-20? |
| $49.99 | 99.7c | 99.7c | cripto_cierre |  | Will Ethereum reach $1,600 December 14-20? |
| $51.40 | 97.0c | 98.0c | deportes_previo |  | Spread: Central Coast Mariners FC (-2.5) |
| $49.92 | 97.3c | 97.8c | deportes_previo |  | Spread: Imisli FK (-1.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4152 | abiertas: 321 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1386 | 98.77c | 99.86% | +1.08 pts | +0.88 a +1.29 | 2 |
| cripto_cierre | tocadas | 1030 | 98.65c | 99.81% | +1.15 pts | +0.88 a +1.42 | 2 |
| deportes_previo | todas | 2290 | 98.14c | 98.86% | +0.72 pts | +0.29 a +1.16 | 26 |
| deportes_previo | tocadas | 1922 | 98.05c | 98.70% | +0.65 pts | +0.14 a +1.16 | 25 |
| otros_cierre | todas | 463 | 98.85c | 100.00% | +1.15 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 316 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 13 | 96.22c | 100.00% | +3.78 pts | +3.47 a +4.10 | 0 |
| post_fin_95_97 | tocadas | 13 | 96.22c | 100.00% | +3.78 pts | +3.47 a +4.10 | 0 |
| TOTAL | todas | 4152 | 98.43c | 99.33% | +0.90 pts | +0.65 a +1.15 | 28 |
| TOTAL | tocadas | 3281 | 98.29c | 99.18% | +0.88 pts | +0.58 a +1.19 | 27 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)

## Veredicto

Aun no hay veredicto: van 44 operaciones cerradas en 10.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
