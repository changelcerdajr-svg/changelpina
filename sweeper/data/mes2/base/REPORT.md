# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 13.2 de 28 | corridas: 329
- Capital inicial: $1,000.00 | valor actual: $1,061.26 | P&L: $+61.26 (+6.13%)
- Efectivo libre: $371.77 | en ordenes abiertas: $529.03 (10) | en posiciones: $158.93 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 492 colocadas, 81 llenadas, 207 tocadas sin llenarse (sorteo 30%), 194 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 27 | 98.92c | 100.00% | 87.5-100.0% | +1.08 pts | $+15.23 | 0.20 |
| deportes_previo | 29 | 98.03c | 100.00% | 88.3-100.0% | +1.97 pts | $+29.98 | 0.28 |
| otros_cierre | 19 | 99.12c | 100.00% | 83.2-100.0% | +0.88 pts | $+8.60 | 0.27 |
| post_fin_95_97 | 3 | 96.30c | 100.00% | 43.8-100.0% | +3.70 pts | $+5.92 | 0.75 |
| TOTAL | 78 | 98.54c | 100.00% | 95.3-100.0% | +1.46 pts | $+59.73 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.80 | 96.1c | 98.9c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 60°F and 61°F on December 23? |
| $53.06 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $49,000 on December 23? |
| $53.06 | 97.8c | 97.8c | otros_cierre |  | Will the US national average gas price be between $3.3600 and $3.3699 on Decembe |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5115 | abiertas: 189 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1836 | 98.76c | 99.56% | +0.81 pts | +0.50 a +1.11 | 8 |
| cripto_cierre | tocadas | 1351 | 98.64c | 99.41% | +0.77 pts | +0.36 a +1.18 | 8 |
| deportes_previo | todas | 2648 | 98.10c | 98.62% | +0.52 pts | +0.08 a +0.96 | 38 |
| deportes_previo | tocadas | 2228 | 98.01c | 98.41% | +0.40 pts | -0.11 a +0.91 | 37 |
| otros_cierre | todas | 594 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 393 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 37 | 96.19c | 100.00% | +3.81 pts | +3.62 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 28 | 96.22c | 100.00% | +3.78 pts | +3.56 a +3.99 | 0 |
| TOTAL | todas | 5115 | 98.41c | 99.13% | +0.72 pts | +0.47 a +0.97 | 46 |
| TOTAL | tocadas | 4000 | 98.27c | 98.91% | +0.64 pts | +0.32 a +0.96 | 45 |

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

Aun no hay veredicto: van 78 operaciones cerradas en 13.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
