# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.4 de 28 | corridas: 306
- Capital inicial: $1,000.00 | valor actual: $1,053.33 | P&L: $+53.33 (+5.33%)
- Efectivo libre: $368.77 | en ordenes abiertas: $525.13 (10) | en posiciones: $156.85 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 459 colocadas, 73 llenadas, 192 tocadas sin llenarse (sorteo 30%), 184 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 26 | 98.96c | 100.00% | 87.1-100.0% | +1.04 pts | $+14.10 | 0.21 |
| deportes_previo | 24 | 98.03c | 100.00% | 86.2-100.0% | +1.97 pts | $+24.76 | 0.26 |
| otros_cierre | 18 | 99.17c | 100.00% | 82.4-100.0% | +0.83 pts | $+7.64 | 0.27 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 70 | 98.61c | 100.00% | 94.8-100.0% | +1.39 pts | $+50.75 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.23 | 96.9c | 99.9c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $52.45 | 97.3c | 98.9c | deportes_previo |  | Alabama State Hornets vs. Hawaii Rainbow Warriors |
| $52.17 | 97.0c | 97.2c | deportes_previo |  | Spread: BG Pathum United (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4892 | abiertas: 243 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1758 | 98.75c | 99.60% | +0.85 pts | +0.56 a +1.14 | 7 |
| cripto_cierre | tocadas | 1295 | 98.63c | 99.46% | +0.83 pts | +0.43 a +1.23 | 7 |
| deportes_previo | todas | 2542 | 98.12c | 98.80% | +0.68 pts | +0.27 a +1.10 | 32 |
| deportes_previo | tocadas | 2141 | 98.03c | 98.62% | +0.60 pts | +0.11 a +1.08 | 31 |
| otros_cierre | todas | 562 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.19 | 0 |
| otros_cierre | tocadas | 370 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 30 | 96.24c | 100.00% | +3.76 pts | +3.56 a +3.96 | 0 |
| post_fin_95_97 | tocadas | 24 | 96.23c | 100.00% | +3.77 pts | +3.54 a +3.99 | 0 |
| TOTAL | todas | 4892 | 98.42c | 99.23% | +0.81 pts | +0.57 a +1.06 | 39 |
| TOTAL | tocadas | 3830 | 98.28c | 99.05% | +0.77 pts | +0.46 a +1.07 | 38 |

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

Aun no hay veredicto: van 70 operaciones cerradas en 12.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
