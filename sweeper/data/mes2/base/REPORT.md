# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 13.2 de 28 | corridas: 331
- Capital inicial: $1,000.00 | valor actual: $1,061.26 | P&L: $+61.26 (+6.13%)
- Efectivo libre: $371.67 | en ordenes abiertas: $529.38 (10) | en posiciones: $158.83 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 494 colocadas, 82 llenadas, 207 tocadas sin llenarse (sorteo 30%), 195 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 28 | 98.94c | 100.00% | 87.9-100.0% | +1.06 pts | $+15.39 | 0.20 |
| deportes_previo | 29 | 98.03c | 100.00% | 88.3-100.0% | +1.97 pts | $+29.98 | 0.28 |
| otros_cierre | 19 | 99.12c | 100.00% | 83.2-100.0% | +0.88 pts | $+8.60 | 0.27 |
| post_fin_95_97 | 3 | 96.30c | 100.00% | 43.8-100.0% | +3.70 pts | $+5.92 | 0.75 |
| TOTAL | 79 | 98.55c | 100.00% | 95.4-100.0% | +1.45 pts | $+59.89 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.80 | 96.1c | 98.9c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 60°F and 61°F on December 23? |
| $53.06 | 97.8c | 97.5c | otros_cierre |  | Will the US national average gas price be between $3.3600 and $3.3699 on Decembe |
| $52.97 | 98.5c | 98.5c | otros_cierre |  | Will the US national average gas price be less than $3.3400 on December 24? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5185 | abiertas: 153 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1881 | 98.75c | 99.57% | +0.82 pts | +0.53 a +1.12 | 8 |
| cripto_cierre | tocadas | 1382 | 98.64c | 99.42% | +0.78 pts | +0.39 a +1.18 | 8 |
| deportes_previo | todas | 2668 | 98.10c | 98.52% | +0.42 pts | -0.03 a +0.88 | 41 |
| deportes_previo | tocadas | 2248 | 98.00c | 98.29% | +0.29 pts | -0.24 a +0.82 | 40 |
| otros_cierre | todas | 598 | 98.87c | 99.83% | +0.97 pts | +0.64 a +1.30 | 1 |
| otros_cierre | tocadas | 396 | 98.68c | 99.75% | +1.07 pts | +0.57 a +1.57 | 1 |
| post_fin_95_97 | todas | 38 | 96.19c | 100.00% | +3.81 pts | +3.62 a +4.00 | 0 |
| post_fin_95_97 | tocadas | 29 | 96.23c | 100.00% | +3.77 pts | +3.57 a +3.98 | 0 |
| TOTAL | todas | 5185 | 98.41c | 99.06% | +0.66 pts | +0.40 a +0.92 | 50 |
| TOTAL | tocadas | 4055 | 98.27c | 98.83% | +0.56 pts | +0.23 a +0.89 | 49 |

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

Aun no hay veredicto: van 79 operaciones cerradas en 13.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
