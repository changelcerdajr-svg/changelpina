# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 9.7 de 28 | corridas: 234
- Capital inicial: $1,000.00 | valor actual: $983.38 | P&L: $-16.62 (-1.66%)
- Efectivo libre: $197.32 | en ordenes abiertas: $392.57 (8) | en posiciones: $391.15 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 370 colocadas, 53 llenadas, 101 tocadas sin llenarse (sorteo 30%), 208 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.01c | 79.01% | 37.6-96.4% | -19.00 pts | $-46.95 | 0.76 |
| cripto_cierre | 13 | 98.92c | 100.00% | 77.2-100.0% | +1.08 pts | $+7.09 | 0.20 |
| deportes_ganador | 17 | 98.05c | 100.00% | 81.6-100.0% | +1.95 pts | $+16.93 | 0.48 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 44 | 98.53c | 97.68% | 88.2-99.6% | -0.84 pts | $-18.96 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.73 | 99.8c | 99.8c | otros_cierre |  | Will Dune 3 or Avengers: Doomsday gross more on their opening weekend? |
| $48.68 | 99.8c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be at least 130m? |
| $42.23 | 98.2c | 99.4c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |
| $6.61 | 99.5c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be between 110m and 130m? |
| $48.95 | 99.3c | 99.1c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 20? |
| $48.96 | 99.0c | 99.9c | clima_cierre |  | Will the highest temperature in Warsaw be 12°C on December 20? |
| $48.96 | 99.2c | 99.2c | clima_cierre |  | Will the highest temperature in London be 9°C on December 20? |
| $48.99 | 98.0c | 99.5c | deportes_ganador |  | Will Panaitolikos Agrinio win on 2026-12-20? |
| $49.03 | 97.3c | 98.8c | deportes_ganador |  | Will Riviera FC win on 2026-12-20? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4013 | abiertas: 634 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1880 | 98.98c | 98.99% | +0.01 pts | -0.44 a +0.46 | 19 |
| clima_cierre | tocadas | 962 | 98.70c | 98.13% | -0.57 pts | -1.43 a +0.28 | 18 |
| cripto_cierre | todas | 1464 | 98.80c | 99.93% | +1.13 pts | +0.99 a +1.27 | 1 |
| cripto_cierre | tocadas | 1071 | 98.69c | 99.91% | +1.21 pts | +1.02 a +1.40 | 1 |
| deportes_ganador | todas | 236 | 98.39c | 99.58% | +1.19 pts | +0.36 a +2.02 | 1 |
| deportes_ganador | tocadas | 179 | 98.26c | 100.00% | +1.74 pts | +1.63 a +1.85 | 0 |
| otros_cierre | todas | 433 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.21 | 0 |
| otros_cierre | tocadas | 294 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 4013 | 98.87c | 99.48% | +0.61 pts | +0.39 a +0.83 | 21 |
| TOTAL | tocadas | 2506 | 98.66c | 99.24% | +0.58 pts | +0.24 a +0.92 | 19 |

Peores casos del registro sombra:

- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Seoul (Incheon) be 7°C on December 18?
- 98.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Munich be 2°C on December 18?
- 98.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Buenos Aires be 32°C on December 17?

## Veredicto

Aun no hay veredicto: van 44 operaciones cerradas en 9.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
