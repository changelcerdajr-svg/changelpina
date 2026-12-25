# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 14.1 de 28 | corridas: 355
- Capital inicial: $1,000.00 | valor actual: $1,069.11 | P&L: $+69.11 (+6.91%)
- Efectivo libre: $321.87 | en ordenes abiertas: $534.20 (10) | en posiciones: $212.98 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 525 colocadas, 94 llenadas, 218 tocadas sin llenarse (sorteo 30%), 203 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 30 | 99.00c | 100.00% | 88.6-100.0% | +1.00 pts | $+15.61 | 0.20 |
| deportes_previo | 32 | 98.07c | 100.00% | 89.3-100.0% | +1.93 pts | $+32.57 | 0.27 |
| otros_cierre | 24 | 98.98c | 100.00% | 86.2-100.0% | +1.02 pts | $+12.81 | 0.29 |
| post_fin_95_97 | 4 | 96.25c | 100.00% | 51.0-100.0% | +3.75 pts | $+8.06 | 0.71 |
| TOTAL | 90 | 98.54c | 100.00% | 95.9-100.0% | +1.46 pts | $+69.05 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.22 | 95.8c | 95.8c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $53.22 | 96.9c | 96.9c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 48°F and 49°F on December 24? |
| $53.09 | 99.2c | 99.2c | deportes_previo |  | Exact Margin: Tie |
| $53.45 | 99.6c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 24, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5373 | abiertas: 271 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1961 | 98.75c | 99.59% | +0.84 pts | +0.56 a +1.12 | 8 |
| cripto_cierre | tocadas | 1421 | 98.63c | 99.44% | +0.80 pts | +0.41 a +1.19 | 8 |
| deportes_previo | todas | 2703 | 98.09c | 98.50% | +0.41 pts | -0.05 a +0.86 | 42 |
| deportes_previo | tocadas | 2278 | 98.00c | 98.31% | +0.31 pts | -0.21 a +0.83 | 40 |
| otros_cierre | todas | 667 | 98.87c | 99.85% | +0.98 pts | +0.68 a +1.28 | 1 |
| otros_cierre | tocadas | 462 | 98.71c | 99.78% | +1.08 pts | +0.65 a +1.50 | 1 |
| post_fin_95_97 | todas | 42 | 96.18c | 100.00% | +3.82 pts | +3.64 a +4.00 | 0 |
| post_fin_95_97 | tocadas | 33 | 96.21c | 100.00% | +3.79 pts | +3.59 a +3.99 | 0 |
| TOTAL | todas | 5373 | 98.42c | 99.08% | +0.66 pts | +0.41 a +0.92 | 51 |
| TOTAL | tocadas | 4194 | 98.28c | 98.87% | +0.59 pts | +0.27 a +0.91 | 49 |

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

Aun no hay veredicto: van 90 operaciones cerradas en 14.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
