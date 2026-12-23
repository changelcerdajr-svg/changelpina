# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.8 de 28 | corridas: 318
- Capital inicial: $1,000.00 | valor actual: $1,056.29 | P&L: $+56.29 (+5.63%)
- Efectivo libre: $370.85 | en ordenes abiertas: $474.63 (9) | en posiciones: $210.97 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 477 colocadas, 78 llenadas, 202 tocadas sin llenarse (sorteo 30%), 188 expiradas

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
| $52.80 | 96.1c | 96.6c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 60°F and 61°F on December 23? |
| $52.72 | 97.6c | 96.6c | deportes_previo |  | Georgetown Hoyas vs. Connecticut Huskies: O/U 183.5 |
| $52.72 | 99.0c | 99.0c | deportes_previo |  | CD Tondela vs. SL Benfica B: O/U 7.5 |
| $52.73 | 99.4c | 99.6c | deportes_previo |  | CD Tondela vs. SL Benfica B: O/U 8.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5018 | abiertas: 253 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1831 | 98.76c | 99.56% | +0.80 pts | +0.50 a +1.10 | 8 |
| cripto_cierre | tocadas | 1348 | 98.64c | 99.41% | +0.77 pts | +0.36 a +1.18 | 8 |
| deportes_previo | todas | 2578 | 98.11c | 98.74% | +0.63 pts | +0.20 a +1.05 | 34 |
| deportes_previo | tocadas | 2169 | 98.02c | 98.55% | +0.53 pts | +0.03 a +1.02 | 33 |
| otros_cierre | todas | 574 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 377 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 35 | 96.24c | 100.00% | +3.76 pts | +3.57 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 28 | 96.22c | 100.00% | +3.78 pts | +3.56 a +3.99 | 0 |
| TOTAL | todas | 5018 | 98.42c | 99.19% | +0.77 pts | +0.52 a +1.01 | 42 |
| TOTAL | tocadas | 3922 | 98.28c | 98.99% | +0.71 pts | +0.40 a +1.02 | 41 |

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

Aun no hay veredicto: van 74 operaciones cerradas en 12.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
