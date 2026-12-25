# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 14.9 de 28 | corridas: 377
- Capital inicial: $1,000.00 | valor actual: $1,076.90 | P&L: $+76.90 (+7.69%)
- Efectivo libre: $324.89 | en ordenes abiertas: $537.58 (10) | en posiciones: $215.20 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 570 colocadas, 104 llenadas, 244 tocadas sin llenarse (sorteo 30%), 212 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 34 | 98.95c | 100.00% | 89.8-100.0% | +1.05 pts | $+18.84 | 0.18 |
| deportes_previo | 34 | 98.13c | 100.00% | 89.8-100.0% | +1.87 pts | $+33.60 | 0.28 |
| otros_cierre | 26 | 99.03c | 100.00% | 87.1-100.0% | +0.97 pts | $+13.13 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 100 | 98.53c | 100.00% | 96.3-100.0% | +1.47 pts | $+77.67 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.73 | 97.7c | 97.5c | deportes_previo |  | Bills vs. Broncos: O/U 24.5 |
| $53.73 | 98.6c | 98.0c | deportes_previo |  | Bills vs. Broncos: O/U 26.5 |
| $53.87 | 97.2c | 96.7c | deportes_previo |  | Spread: Warriors (-23.5) |
| $53.87 | 98.7c | 98.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 25, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5626 | abiertas: 327 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2091 | 98.75c | 99.62% | +0.86 pts | +0.60 a +1.13 | 8 |
| cripto_cierre | tocadas | 1505 | 98.63c | 99.47% | +0.84 pts | +0.47 a +1.21 | 8 |
| deportes_previo | todas | 2741 | 98.10c | 98.49% | +0.39 pts | -0.06 a +0.84 | 43 |
| deportes_previo | tocadas | 2305 | 98.00c | 98.33% | +0.33 pts | -0.19 a +0.85 | 40 |
| otros_cierre | todas | 746 | 98.88c | 99.87% | +0.98 pts | +0.72 a +1.25 | 1 |
| otros_cierre | tocadas | 512 | 98.71c | 99.80% | +1.09 pts | +0.71 a +1.48 | 1 |
| post_fin_95_97 | todas | 48 | 96.24c | 100.00% | +3.76 pts | +3.59 a +3.93 | 0 |
| post_fin_95_97 | tocadas | 38 | 96.26c | 100.00% | +3.74 pts | +3.56 a +3.92 | 0 |
| TOTAL | todas | 5626 | 98.43c | 99.10% | +0.67 pts | +0.43 a +0.92 | 52 |
| TOTAL | tocadas | 4360 | 98.29c | 98.91% | +0.62 pts | +0.32 a +0.93 | 49 |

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

Aun no hay veredicto: van 100 operaciones cerradas en 14.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
