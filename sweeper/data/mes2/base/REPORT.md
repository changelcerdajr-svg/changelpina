# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 14.7 de 28 | corridas: 372
- Capital inicial: $1,000.00 | valor actual: $1,075.04 | P&L: $+75.04 (+7.50%)
- Efectivo libre: $323.69 | en ordenes abiertas: $483.58 (9) | en posiciones: $268.26 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 562 colocadas, 102 llenadas, 239 tocadas sin llenarse (sorteo 30%), 212 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 33 | 98.99c | 100.00% | 89.6-100.0% | +1.01 pts | $+17.41 | 0.19 |
| deportes_previo | 33 | 98.10c | 100.00% | 89.6-100.0% | +1.90 pts | $+33.00 | 0.28 |
| otros_cierre | 25 | 99.00c | 100.00% | 86.7-100.0% | +1.00 pts | $+13.02 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 97 | 98.52c | 100.00% | 96.2-100.0% | +1.48 pts | $+75.53 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.57 | 98.9c | 98.5c | deportes_previo |  | Shabab Al Ahli Dubai vs. Al Wahda FC (UAE): O/U 7.5 |
| $53.75 | 97.4c | 97.4c | cripto_cierre |  | Bitcoin Up or Down - December 25, 12:00PM-1:00PM ET |
| $53.73 | 97.7c | 97.5c | deportes_previo |  | Bills vs. Broncos: O/U 24.5 |
| $53.73 | 98.6c | 98.4c | deportes_previo |  | Bills vs. Broncos: O/U 26.5 |
| $53.48 | 99.8c | 99.7c | otros_cierre |  | Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5585 | abiertas: 345 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2082 | 98.75c | 99.62% | +0.86 pts | +0.60 a +1.13 | 8 |
| cripto_cierre | tocadas | 1500 | 98.63c | 99.47% | +0.83 pts | +0.47 a +1.20 | 8 |
| deportes_previo | todas | 2721 | 98.10c | 98.51% | +0.41 pts | -0.04 a +0.86 | 42 |
| deportes_previo | tocadas | 2288 | 98.00c | 98.32% | +0.32 pts | -0.21 a +0.84 | 40 |
| otros_cierre | todas | 734 | 98.87c | 99.86% | +0.99 pts | +0.72 a +1.26 | 1 |
| otros_cierre | tocadas | 508 | 98.70c | 99.80% | +1.10 pts | +0.71 a +1.49 | 1 |
| post_fin_95_97 | todas | 48 | 96.24c | 100.00% | +3.76 pts | +3.59 a +3.93 | 0 |
| post_fin_95_97 | tocadas | 38 | 96.26c | 100.00% | +3.74 pts | +3.56 a +3.92 | 0 |
| TOTAL | todas | 5585 | 98.43c | 99.11% | +0.69 pts | +0.44 a +0.93 | 51 |
| TOTAL | tocadas | 4334 | 98.29c | 98.90% | +0.62 pts | +0.31 a +0.92 | 49 |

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

Aun no hay veredicto: van 97 operaciones cerradas en 14.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
