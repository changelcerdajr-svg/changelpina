# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 14.7 de 28 | corridas: 370
- Capital inicial: $1,000.00 | valor actual: $1,074.85 | P&L: $+74.85 (+7.49%)
- Efectivo libre: $323.36 | en ordenes abiertas: $429.55 (8) | en posiciones: $321.97 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 557 colocadas, 101 llenadas, 237 tocadas sin llenarse (sorteo 30%), 211 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 31 | 98.97c | 100.00% | 89.0-100.0% | +1.03 pts | $+16.76 | 0.20 |
| deportes_previo | 33 | 98.10c | 100.00% | 89.6-100.0% | +1.90 pts | $+33.00 | 0.28 |
| otros_cierre | 25 | 99.00c | 100.00% | 86.7-100.0% | +1.00 pts | $+13.02 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 95 | 98.50c | 100.00% | 96.1-100.0% | +1.50 pts | $+74.88 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.57 | 98.9c | 98.5c | deportes_previo |  | Shabab Al Ahli Dubai vs. Al Wahda FC (UAE): O/U 7.5 |
| $53.74 | 99.1c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,500 on December 25? |
| $53.73 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be between $46,000 and $48,000 on December 25? |
| $53.73 | 97.7c | 97.5c | deportes_previo |  | Bills vs. Broncos: O/U 24.5 |
| $53.73 | 98.6c | 98.4c | deportes_previo |  | Bills vs. Broncos: O/U 26.5 |
| $53.48 | 99.8c | 99.7c | otros_cierre |  | Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5524 | abiertas: 384 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2025 | 98.75c | 99.60% | +0.86 pts | +0.59 a +1.13 | 8 |
| cripto_cierre | tocadas | 1469 | 98.63c | 99.46% | +0.83 pts | +0.45 a +1.20 | 8 |
| deportes_previo | todas | 2721 | 98.10c | 98.51% | +0.41 pts | -0.04 a +0.86 | 42 |
| deportes_previo | tocadas | 2288 | 98.00c | 98.32% | +0.32 pts | -0.21 a +0.84 | 40 |
| otros_cierre | todas | 730 | 98.87c | 99.86% | +1.00 pts | +0.73 a +1.27 | 1 |
| otros_cierre | tocadas | 507 | 98.70c | 99.80% | +1.10 pts | +0.71 a +1.49 | 1 |
| post_fin_95_97 | todas | 48 | 96.24c | 100.00% | +3.76 pts | +3.59 a +3.93 | 0 |
| post_fin_95_97 | tocadas | 38 | 96.26c | 100.00% | +3.74 pts | +3.56 a +3.92 | 0 |
| TOTAL | todas | 5524 | 98.42c | 99.10% | +0.68 pts | +0.44 a +0.93 | 51 |
| TOTAL | tocadas | 4302 | 98.28c | 98.90% | +0.61 pts | +0.30 a +0.92 | 49 |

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

Aun no hay veredicto: van 95 operaciones cerradas en 14.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
