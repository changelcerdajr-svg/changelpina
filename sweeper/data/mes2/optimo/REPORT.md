# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 12.7 de 28 | corridas: 315
- Capital inicial: $1,000.00 | valor actual: $996.24 | P&L: $-3.76 (-0.38%)
- Efectivo libre: $348.68 | en ordenes abiertas: $398.10 (8) | en posiciones: $248.58 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 509 colocadas, 79 llenadas, 175 tocadas sin llenarse (sorteo 30%), 247 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 11 | 98.50c | 90.54% | 62.3-98.4% | -7.96 pts | $-43.65 | 0.85 |
| cripto_cierre | 23 | 99.05c | 100.00% | 85.7-100.0% | +0.95 pts | $+10.99 | 0.21 |
| deportes_ganador | 23 | 98.12c | 100.00% | 85.7-100.0% | +1.88 pts | $+21.94 | 0.47 |
| otros_cierre | 17 | 99.25c | 100.00% | 81.6-100.0% | +0.75 pts | $+6.07 | 0.82 |
| TOTAL | 74 | 98.72c | 98.60% | 92.7-99.8% | -0.12 pts | $-4.65 | 0.53 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.57 | 99.6c | 99.8c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |
| $49.65 | 98.5c | 99.9c | clima_cierre |  | Will the highest temperature in London be 14°C on December 23? |
| $49.77 | 99.0c | 99.0c | cripto_cierre |  | Will the price of Bitcoin be between $42,000 and $44,000 on December 23? |
| $49.81 | 98.6c | 98.6c | otros_cierre |  | Will Google (GOOGL) close above $275 on December 23? |
| $49.78 | 97.3c | 97.5c | deportes_ganador |  | Idaho Vandals vs. Arizona State Sun Devils |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5385 | abiertas: 542 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2571 | 99.01c | 99.07% | +0.06 pts | -0.31 a +0.43 | 24 |
| clima_cierre | tocadas | 1349 | 98.74c | 98.30% | -0.44 pts | -1.13 a +0.25 | 23 |
| cripto_cierre | todas | 1915 | 98.77c | 99.58% | +0.81 pts | +0.52 a +1.10 | 8 |
| cripto_cierre | tocadas | 1381 | 98.66c | 99.42% | +0.76 pts | +0.36 a +1.16 | 8 |
| deportes_ganador | todas | 338 | 98.40c | 99.41% | +1.01 pts | +0.19 a +1.83 | 2 |
| deportes_ganador | tocadas | 246 | 98.25c | 99.59% | +1.34 pts | +0.53 a +2.14 | 1 |
| otros_cierre | todas | 561 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 370 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 5385 | 98.87c | 99.37% | +0.50 pts | +0.29 a +0.71 | 34 |
| TOTAL | tocadas | 3346 | 98.66c | 99.04% | +0.38 pts | +0.05 a +0.71 | 32 |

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

Aun no hay veredicto: van 74 operaciones cerradas en 12.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
