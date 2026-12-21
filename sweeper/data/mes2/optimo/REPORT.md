# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 10.1 de 28 | corridas: 246
- Capital inicial: $1,000.00 | valor actual: $983.93 | P&L: $-16.07 (-1.61%)
- Efectivo libre: $198.79 | en ordenes abiertas: $491.97 (10) | en posiciones: $293.88 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 383 colocadas, 56 llenadas, 105 tocadas sin llenarse (sorteo 30%), 212 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.45c | 86.95% | 52.9-97.8% | -11.50 pts | $-45.72 | 0.82 |
| cripto_cierre | 13 | 98.92c | 100.00% | 77.2-100.0% | +1.08 pts | $+7.09 | 0.20 |
| deportes_ganador | 19 | 98.01c | 100.00% | 83.2-100.0% | +1.99 pts | $+19.29 | 0.47 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 49 | 98.53c | 97.92% | 89.3-99.6% | -0.61 pts | $-15.37 | 0.46 |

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
| $49.17 | 99.4c | 98.8c | deportes_ganador |  | The Hunger Games: Sunrise on the Reaping vs. Dune: Part Three Opening Weekend Bo |
| $49.23 | 97.0c | 95.1c | clima_cierre |  | Will the highest temperature in London be 8°C on December 21? |
| $49.23 | 99.7c | 99.7c | clima_cierre |  | Will the highest temperature in Warsaw be 12°C on December 21? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4179 | abiertas: 596 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1939 | 98.98c | 99.02% | +0.04 pts | -0.40 a +0.47 | 19 |
| clima_cierre | tocadas | 1004 | 98.71c | 98.21% | -0.51 pts | -1.32 a +0.31 | 18 |
| cripto_cierre | todas | 1521 | 98.80c | 99.93% | +1.13 pts | +0.99 a +1.27 | 1 |
| cripto_cierre | tocadas | 1101 | 98.69c | 99.91% | +1.22 pts | +1.03 a +1.40 | 1 |
| deportes_ganador | todas | 267 | 98.39c | 99.25% | +0.86 pts | -0.18 a +1.90 | 2 |
| deportes_ganador | tocadas | 194 | 98.25c | 99.48% | +1.24 pts | +0.22 a +2.26 | 1 |
| otros_cierre | todas | 452 | 98.85c | 100.00% | +1.15 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 307 | 98.66c | 100.00% | +1.34 pts | +1.28 a +1.40 | 0 |
| TOTAL | todas | 4179 | 98.86c | 99.47% | +0.61 pts | +0.39 a +0.83 | 22 |
| TOTAL | tocadas | 2606 | 98.66c | 99.23% | +0.57 pts | +0.23 a +0.90 | 20 |

Peores casos del registro sombra:

- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Seoul (Incheon) be 7°C on December 18?
- 98.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Munich be 2°C on December 18?

## Veredicto

Aun no hay veredicto: van 49 operaciones cerradas en 10.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
