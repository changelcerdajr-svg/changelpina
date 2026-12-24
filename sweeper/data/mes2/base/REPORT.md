# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 13.7 de 28 | corridas: 345
- Capital inicial: $1,000.00 | valor actual: $1,066.84 | P&L: $+66.84 (+6.68%)
- Efectivo libre: $268.42 | en ordenes abiertas: $585.65 (11) | en posiciones: $212.56 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 510 colocadas, 90 llenadas, 208 tocadas sin llenarse (sorteo 30%), 201 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 30 | 99.00c | 100.00% | 88.6-100.0% | +1.00 pts | $+15.61 | 0.20 |
| deportes_previo | 31 | 98.02c | 100.00% | 89.0-100.0% | +1.98 pts | $+32.36 | 0.27 |
| otros_cierre | 21 | 99.03c | 100.00% | 84.5-100.0% | +0.97 pts | $+10.60 | 0.29 |
| post_fin_95_97 | 4 | 96.25c | 100.00% | 51.0-100.0% | +3.75 pts | $+8.06 | 0.71 |
| TOTAL | 86 | 98.52c | 100.00% | 95.7-100.0% | +1.48 pts | $+66.63 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.06 | 99.6c | 99.6c | deportes_previo |  | El Ittihad SC El Iskandary vs. ZED FC: O/U 6.5 |
| $53.06 | 99.2c | 99.6c | otros_cierre |  | Will Microsoft Corporation (MSFT) hit (HIGH) $480 Week of December 21 2026? |
| $53.09 | 98.3c | 98.3c | otros_cierre |  | Will SpaceX (SPCX) close at $140-$145 on the final day of trading of the week of |
| $53.34 | 98.4c | 98.4c | otros_cierre |  | Will Apple (AAPL) close at $335-$340 on the final day of trading of the week of  |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5277 | abiertas: 274 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1945 | 98.76c | 99.59% | +0.83 pts | +0.54 a +1.11 | 8 |
| cripto_cierre | tocadas | 1414 | 98.64c | 99.43% | +0.79 pts | +0.40 a +1.19 | 8 |
| deportes_previo | todas | 2680 | 98.09c | 98.53% | +0.43 pts | -0.02 a +0.88 | 41 |
| deportes_previo | tocadas | 2259 | 98.00c | 98.30% | +0.30 pts | -0.23 a +0.83 | 40 |
| otros_cierre | todas | 610 | 98.86c | 99.84% | +0.97 pts | +0.65 a +1.30 | 1 |
| otros_cierre | tocadas | 405 | 98.67c | 99.75% | +1.08 pts | +0.59 a +1.57 | 1 |
| post_fin_95_97 | todas | 42 | 96.18c | 100.00% | +3.82 pts | +3.64 a +4.00 | 0 |
| post_fin_95_97 | tocadas | 33 | 96.21c | 100.00% | +3.79 pts | +3.59 a +3.99 | 0 |
| TOTAL | todas | 5277 | 98.41c | 99.08% | +0.67 pts | +0.41 a +0.92 | 50 |
| TOTAL | tocadas | 4111 | 98.27c | 98.84% | +0.57 pts | +0.25 a +0.90 | 49 |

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

Aun no hay veredicto: van 86 operaciones cerradas en 13.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
