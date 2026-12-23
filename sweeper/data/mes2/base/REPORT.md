# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.7 de 28 | corridas: 315
- Capital inicial: $1,000.00 | valor actual: $1,055.99 | P&L: $+55.99 (+5.60%)
- Efectivo libre: $265.56 | en ordenes abiertas: $632.72 (12) | en posiciones: $158.17 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 475 colocadas, 77 llenadas, 199 tocadas sin llenarse (sorteo 30%), 187 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 26 | 98.96c | 100.00% | 87.1-100.0% | +1.04 pts | $+14.10 | 0.21 |
| deportes_previo | 26 | 97.96c | 100.00% | 87.1-100.0% | +2.04 pts | $+27.83 | 0.27 |
| otros_cierre | 19 | 99.12c | 100.00% | 83.2-100.0% | +0.88 pts | $+8.60 | 0.27 |
| post_fin_95_97 | 3 | 96.30c | 100.00% | 43.8-100.0% | +3.70 pts | $+5.92 | 0.75 |
| TOTAL | 74 | 98.54c | 100.00% | 95.1-100.0% | +1.46 pts | $+56.45 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.72 | 97.6c | 96.7c | deportes_previo |  | Georgetown Hoyas vs. Connecticut Huskies: O/U 183.5 |
| $52.72 | 99.0c | 98.9c | deportes_previo |  | CD Tondela vs. SL Benfica B: O/U 7.5 |
| $52.73 | 99.4c | 99.6c | deportes_previo |  | CD Tondela vs. SL Benfica B: O/U 8.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4929 | abiertas: 321 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1763 | 98.75c | 99.55% | +0.80 pts | +0.48 a +1.11 | 8 |
| cripto_cierre | tocadas | 1299 | 98.63c | 99.38% | +0.76 pts | +0.33 a +1.18 | 8 |
| deportes_previo | todas | 2560 | 98.12c | 98.81% | +0.69 pts | +0.28 a +1.11 | 32 |
| deportes_previo | tocadas | 2153 | 98.02c | 98.63% | +0.61 pts | +0.12 a +1.09 | 31 |
| otros_cierre | todas | 571 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 374 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 35 | 96.24c | 100.00% | +3.76 pts | +3.57 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 28 | 96.22c | 100.00% | +3.78 pts | +3.56 a +3.99 | 0 |
| TOTAL | todas | 4929 | 98.42c | 99.22% | +0.80 pts | +0.56 a +1.05 | 40 |
| TOTAL | tocadas | 3854 | 98.28c | 99.03% | +0.75 pts | +0.44 a +1.06 | 39 |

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

Aun no hay veredicto: van 74 operaciones cerradas en 12.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
