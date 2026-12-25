# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 14.3 de 28 | corridas: 359
- Capital inicial: $1,000.00 | valor actual: $1,069.59 | P&L: $+69.59 (+6.96%)
- Efectivo libre: $321.45 | en ordenes abiertas: $588.14 (11) | en posiciones: $159.89 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 531 colocadas, 94 llenadas, 219 tocadas sin llenarse (sorteo 30%), 207 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 30 | 99.00c | 100.00% | 88.6-100.0% | +1.00 pts | $+15.61 | 0.20 |
| deportes_previo | 33 | 98.10c | 100.00% | 89.6-100.0% | +1.90 pts | $+33.00 | 0.28 |
| otros_cierre | 24 | 98.98c | 100.00% | 86.2-100.0% | +1.02 pts | $+12.81 | 0.29 |
| post_fin_95_97 | 4 | 96.25c | 100.00% | 51.0-100.0% | +3.75 pts | $+8.06 | 0.71 |
| TOTAL | 91 | 98.55c | 100.00% | 95.9-100.0% | +1.45 pts | $+69.48 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.22 | 95.8c | 95.8c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $53.22 | 96.9c | 96.9c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 48°F and 49°F on December 24? |
| $53.45 | 99.6c | 99.8c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 24, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5479 | abiertas: 222 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2013 | 98.75c | 99.60% | +0.85 pts | +0.58 a +1.13 | 8 |
| cripto_cierre | tocadas | 1462 | 98.63c | 99.45% | +0.82 pts | +0.44 a +1.20 | 8 |
| deportes_previo | todas | 2713 | 98.10c | 98.51% | +0.41 pts | -0.04 a +0.86 | 42 |
| deportes_previo | tocadas | 2285 | 98.00c | 98.32% | +0.31 pts | -0.21 a +0.84 | 40 |
| otros_cierre | todas | 710 | 98.85c | 99.86% | +1.01 pts | +0.73 a +1.29 | 1 |
| otros_cierre | tocadas | 500 | 98.70c | 99.80% | +1.10 pts | +0.71 a +1.50 | 1 |
| post_fin_95_97 | todas | 43 | 96.20c | 100.00% | +3.80 pts | +3.62 a +3.98 | 0 |
| post_fin_95_97 | tocadas | 33 | 96.21c | 100.00% | +3.79 pts | +3.59 a +3.99 | 0 |
| TOTAL | todas | 5479 | 98.42c | 99.10% | +0.68 pts | +0.43 a +0.93 | 51 |
| TOTAL | tocadas | 4280 | 98.28c | 98.89% | +0.61 pts | +0.30 a +0.92 | 49 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | tocada | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET

## Veredicto

Aun no hay veredicto: van 91 operaciones cerradas en 14.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
