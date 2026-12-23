# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.4 de 28 | corridas: 307
- Capital inicial: $1,000.00 | valor actual: $1,053.85 | P&L: $+53.85 (+5.38%)
- Efectivo libre: $423.39 | en ordenes abiertas: $578.31 (11) | en posiciones: $52.17 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 462 colocadas, 73 llenadas, 192 tocadas sin llenarse (sorteo 30%), 186 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 26 | 98.96c | 100.00% | 87.1-100.0% | +1.04 pts | $+14.10 | 0.21 |
| deportes_previo | 25 | 98.00c | 100.00% | 86.7-100.0% | +2.00 pts | $+26.22 | 0.26 |
| otros_cierre | 18 | 99.17c | 100.00% | 82.4-100.0% | +0.83 pts | $+7.64 | 0.27 |
| post_fin_95_97 | 3 | 96.30c | 100.00% | 43.8-100.0% | +3.70 pts | $+5.92 | 0.75 |
| TOTAL | 72 | 98.57c | 100.00% | 94.9-100.0% | +1.43 pts | $+53.87 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.17 | 97.0c | 97.0c | deportes_previo |  | Spread: BG Pathum United (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4895 | abiertas: 244 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1758 | 98.75c | 99.60% | +0.85 pts | +0.56 a +1.14 | 7 |
| cripto_cierre | tocadas | 1295 | 98.63c | 99.46% | +0.83 pts | +0.43 a +1.23 | 7 |
| deportes_previo | todas | 2544 | 98.12c | 98.80% | +0.69 pts | +0.27 a +1.10 | 32 |
| deportes_previo | tocadas | 2143 | 98.02c | 98.62% | +0.60 pts | +0.11 a +1.09 | 31 |
| otros_cierre | todas | 562 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.19 | 0 |
| otros_cierre | tocadas | 370 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 31 | 96.26c | 100.00% | +3.74 pts | +3.54 a +3.94 | 0 |
| post_fin_95_97 | tocadas | 25 | 96.26c | 100.00% | +3.74 pts | +3.52 a +3.96 | 0 |
| TOTAL | todas | 4895 | 98.42c | 99.23% | +0.82 pts | +0.57 a +1.06 | 39 |
| TOTAL | tocadas | 3833 | 98.28c | 99.05% | +0.77 pts | +0.46 a +1.07 | 38 |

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

Aun no hay veredicto: van 72 operaciones cerradas en 12.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
