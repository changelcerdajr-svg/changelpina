# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 12.9 de 28 | corridas: 320
- Capital inicial: $1,000.00 | valor actual: $997.90 | P&L: $-2.10 (-0.21%)
- Efectivo libre: $349.35 | en ordenes abiertas: $448.25 (9) | en posiciones: $198.81 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 514 colocadas, 80 llenadas, 176 tocadas sin llenarse (sorteo 30%), 249 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 11 | 98.50c | 90.54% | 62.3-98.4% | -7.96 pts | $-43.65 | 0.85 |
| cripto_cierre | 25 | 99.04c | 100.00% | 86.7-100.0% | +0.96 pts | $+12.05 | 0.20 |
| deportes_ganador | 23 | 98.12c | 100.00% | 85.7-100.0% | +1.88 pts | $+21.94 | 0.47 |
| otros_cierre | 17 | 99.25c | 100.00% | 81.6-100.0% | +0.75 pts | $+6.07 | 0.82 |
| TOTAL | 76 | 98.73c | 98.64% | 92.9-99.8% | -0.09 pts | $-3.59 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.57 | 99.6c | 99.8c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |
| $49.65 | 98.5c | 99.8c | clima_cierre |  | Will the highest temperature in London be 14°C on December 23? |
| $49.81 | 98.6c | 100.0c | otros_cierre |  | Will Google (GOOGL) close above $275 on December 23? |
| $49.78 | 97.3c | 97.5c | deportes_ganador |  | Idaho Vandals vs. Arizona State Sun Devils |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5483 | abiertas: 490 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2589 | 99.01c | 99.07% | +0.07 pts | -0.30 a +0.43 | 24 |
| clima_cierre | tocadas | 1362 | 98.74c | 98.31% | -0.43 pts | -1.11 a +0.25 | 23 |
| cripto_cierre | todas | 1984 | 98.78c | 99.60% | +0.81 pts | +0.53 a +1.09 | 8 |
| cripto_cierre | tocadas | 1430 | 98.67c | 99.44% | +0.78 pts | +0.39 a +1.16 | 8 |
| deportes_ganador | todas | 339 | 98.40c | 99.41% | +1.01 pts | +0.20 a +1.83 | 2 |
| deportes_ganador | tocadas | 247 | 98.25c | 99.60% | +1.35 pts | +0.54 a +2.15 | 1 |
| otros_cierre | todas | 571 | 98.87c | 100.00% | +1.13 pts | +1.07 a +1.18 | 0 |
| otros_cierre | tocadas | 378 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 5483 | 98.87c | 99.38% | +0.51 pts | +0.30 a +0.71 | 34 |
| TOTAL | tocadas | 3417 | 98.67c | 99.06% | +0.40 pts | +0.08 a +0.72 | 32 |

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

Aun no hay veredicto: van 76 operaciones cerradas en 12.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
