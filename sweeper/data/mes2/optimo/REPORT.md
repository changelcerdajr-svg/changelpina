# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 13.6 de 28 | corridas: 341
- Capital inicial: $1,000.00 | valor actual: $1,000.17 | P&L: $+0.17 (+0.02%)
- Efectivo libre: $255.77 | en ordenes abiertas: $497.84 (10) | en posiciones: $245.84 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 548 colocadas, 85 llenadas, 190 tocadas sin llenarse (sorteo 30%), 263 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 13 | 98.58c | 92.02% | 66.7-98.6% | -6.57 pts | $-42.69 | 0.88 |
| cripto_cierre | 25 | 99.04c | 100.00% | 86.7-100.0% | +0.96 pts | $+12.05 | 0.20 |
| deportes_ganador | 24 | 98.09c | 100.00% | 86.2-100.0% | +1.91 pts | $+23.32 | 0.48 |
| otros_cierre | 18 | 99.21c | 100.00% | 82.4-100.0% | +0.79 pts | $+6.78 | 0.79 |
| TOTAL | 80 | 98.71c | 98.70% | 93.3-99.8% | -0.01 pts | $-0.55 | 0.53 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.90 | 99.3c | 99.7c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 24? |
| $49.58 | 99.2c | 99.6c | otros_cierre |  | Will Microsoft Corporation (MSFT) hit (HIGH) $480 Week of December 21 2026? |
| $46.63 | 98.7c | 99.2c | otros_cierre |  | Will Micron Technology, Inc. (MU) hit (LOW) $720 Week of December 21 2026? |
| $49.98 | 98.4c | 98.5c | clima_cierre |  | Will it rain in San Francisco, CA on December 23? |
| $49.74 | 98.4c | 98.5c | deportes_ganador |  | C.J. Stroud: 2+ Touchdowns |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5722 | abiertas: 620 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2739 | 99.00c | 99.09% | +0.08 pts | -0.27 a +0.44 | 25 |
| clima_cierre | tocadas | 1472 | 98.74c | 98.37% | -0.37 pts | -1.02 a +0.27 | 24 |
| cripto_cierre | todas | 2048 | 98.77c | 99.61% | +0.84 pts | +0.57 a +1.11 | 8 |
| cripto_cierre | tocadas | 1471 | 98.66c | 99.46% | +0.80 pts | +0.42 a +1.17 | 8 |
| deportes_ganador | todas | 341 | 98.39c | 99.41% | +1.02 pts | +0.21 a +1.84 | 2 |
| deportes_ganador | tocadas | 248 | 98.24c | 99.60% | +1.35 pts | +0.55 a +2.15 | 1 |
| otros_cierre | todas | 594 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 395 | 98.68c | 100.00% | +1.32 pts | +1.27 a +1.38 | 0 |
| TOTAL | todas | 5722 | 98.87c | 99.39% | +0.52 pts | +0.32 a +0.72 | 35 |
| TOTAL | tocadas | 3586 | 98.67c | 99.08% | +0.41 pts | +0.10 a +0.72 | 33 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?

## Veredicto

Aun no hay veredicto: van 80 operaciones cerradas en 13.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
