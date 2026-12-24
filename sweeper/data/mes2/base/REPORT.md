# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 13.1 de 28 | corridas: 326
- Capital inicial: $1,000.00 | valor actual: $1,061.26 | P&L: $+61.26 (+6.13%)
- Efectivo libre: $372.69 | en ordenes abiertas: $634.23 (12) | en posiciones: $52.80 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 488 colocadas, 79 llenadas, 205 tocadas sin llenarse (sorteo 30%), 192 expiradas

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

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5061 | abiertas: 237 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1834 | 98.76c | 99.56% | +0.80 pts | +0.50 a +1.11 | 8 |
| cripto_cierre | tocadas | 1351 | 98.64c | 99.41% | +0.77 pts | +0.36 a +1.18 | 8 |
| deportes_previo | todas | 2607 | 98.11c | 98.75% | +0.64 pts | +0.22 a +1.06 | 34 |
| deportes_previo | tocadas | 2187 | 98.02c | 98.56% | +0.54 pts | +0.05 a +1.03 | 33 |
| otros_cierre | todas | 583 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 384 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 37 | 96.19c | 100.00% | +3.81 pts | +3.62 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 28 | 96.22c | 100.00% | +3.78 pts | +3.56 a +3.99 | 0 |
| TOTAL | todas | 5061 | 98.42c | 99.20% | +0.78 pts | +0.54 a +1.02 | 42 |
| TOTAL | tocadas | 3950 | 98.28c | 99.00% | +0.72 pts | +0.41 a +1.03 | 41 |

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

Aun no hay veredicto: van 78 operaciones cerradas en 13.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
