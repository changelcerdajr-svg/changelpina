# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 13.0 de 28 | corridas: 324
- Capital inicial: $1,000.00 | valor actual: $998.07 | P&L: $-1.93 (-0.19%)
- Efectivo libre: $349.56 | en ordenes abiertas: $548.33 (11) | en posiciones: $99.44 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 519 colocadas, 80 llenadas, 177 tocadas sin llenarse (sorteo 30%), 251 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 12 | 98.59c | 91.34% | 64.6-98.5% | -7.25 pts | $-43.45 | 0.88 |
| cripto_cierre | 25 | 99.04c | 100.00% | 86.7-100.0% | +0.96 pts | $+12.05 | 0.20 |
| deportes_ganador | 23 | 98.12c | 100.00% | 85.7-100.0% | +1.88 pts | $+21.94 | 0.47 |
| otros_cierre | 18 | 99.21c | 100.00% | 82.4-100.0% | +0.79 pts | $+6.78 | 0.79 |
| TOTAL | 78 | 98.74c | 98.67% | 93.1-99.8% | -0.06 pts | $-2.68 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.65 | 98.5c | 99.9c | clima_cierre |  | Will the highest temperature in London be 14°C on December 23? |
| $49.78 | 97.3c | 97.5c | deportes_ganador |  | Idaho Vandals vs. Arizona State Sun Devils |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5535 | abiertas: 469 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2634 | 99.01c | 99.05% | +0.04 pts | -0.33 a +0.41 | 25 |
| clima_cierre | tocadas | 1399 | 98.75c | 98.28% | -0.46 pts | -1.14 a +0.21 | 24 |
| cripto_cierre | todas | 1987 | 98.78c | 99.60% | +0.81 pts | +0.54 a +1.09 | 8 |
| cripto_cierre | tocadas | 1433 | 98.66c | 99.44% | +0.78 pts | +0.39 a +1.16 | 8 |
| deportes_ganador | todas | 340 | 98.39c | 99.41% | +1.02 pts | +0.20 a +1.83 | 2 |
| deportes_ganador | tocadas | 247 | 98.25c | 99.60% | +1.35 pts | +0.54 a +2.15 | 1 |
| otros_cierre | todas | 574 | 98.87c | 100.00% | +1.13 pts | +1.07 a +1.18 | 0 |
| otros_cierre | tocadas | 380 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| TOTAL | todas | 5535 | 98.88c | 99.37% | +0.49 pts | +0.28 a +0.70 | 35 |
| TOTAL | tocadas | 3459 | 98.67c | 99.05% | +0.38 pts | +0.05 a +0.70 | 33 |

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

Aun no hay veredicto: van 78 operaciones cerradas en 13.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
