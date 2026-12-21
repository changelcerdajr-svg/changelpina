# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 10.9 de 28 | corridas: 268
- Capital inicial: $1,000.00 | valor actual: $984.90 | P&L: $-15.10 (-1.51%)
- Efectivo libre: $200.74 | en ordenes abiertas: $393.64 (8) | en posiciones: $391.99 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 413 colocadas, 62 llenadas, 119 tocadas sin llenarse (sorteo 30%), 224 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 8 | 98.45c | 86.95% | 52.9-97.8% | -11.50 pts | $-45.72 | 0.82 |
| cripto_cierre | 16 | 98.98c | 100.00% | 80.6-100.0% | +1.02 pts | $+8.28 | 0.21 |
| deportes_ganador | 20 | 98.05c | 100.00% | 83.9-100.0% | +1.95 pts | $+19.84 | 0.46 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 53 | 98.58c | 98.07% | 90.1-99.7% | -0.50 pts | $-13.63 | 0.45 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.73 | 99.8c | 99.8c | otros_cierre |  | Will Dune 3 or Avengers: Doomsday gross more on their opening weekend? |
| $48.68 | 99.8c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be at least 130m? |
| $42.23 | 98.2c | 93.8c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |
| $6.61 | 99.5c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be between 110m and 130m? |
| $49.17 | 99.4c | 100.0c | deportes_ganador |  | The Hunger Games: Sunrise on the Reaping vs. Dune: Part Three Opening Weekend Bo |
| $49.23 | 97.0c | 96.8c | clima_cierre |  | Will the highest temperature in London be 8°C on December 21? |
| $49.23 | 99.7c | 99.6c | clima_cierre |  | Will the highest temperature in Warsaw be 12°C on December 21? |
| $48.93 | 97.9c | 98.5c | deportes_ganador |  | VMI Keydets vs. Virginia Tech Hokies |
| $49.19 | 99.8c | 99.9c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 21? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4619 | abiertas: 522 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2153 | 99.00c | 99.02% | +0.03 pts | -0.39 a +0.44 | 21 |
| clima_cierre | tocadas | 1112 | 98.73c | 98.20% | -0.53 pts | -1.31 a +0.25 | 20 |
| cripto_cierre | todas | 1694 | 98.80c | 99.94% | +1.14 pts | +1.02 a +1.26 | 1 |
| cripto_cierre | tocadas | 1222 | 98.69c | 99.92% | +1.23 pts | +1.07 a +1.40 | 1 |
| deportes_ganador | todas | 287 | 98.41c | 99.30% | +0.89 pts | -0.08 a +1.85 | 2 |
| deportes_ganador | tocadas | 205 | 98.25c | 99.51% | +1.26 pts | +0.29 a +2.23 | 1 |
| otros_cierre | todas | 485 | 98.87c | 100.00% | +1.13 pts | +1.07 a +1.18 | 0 |
| otros_cierre | tocadas | 323 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| TOTAL | todas | 4619 | 98.88c | 99.48% | +0.60 pts | +0.40 a +0.81 | 24 |
| TOTAL | tocadas | 2862 | 98.67c | 99.23% | +0.56 pts | +0.24 a +0.88 | 22 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?

## Veredicto

Aun no hay veredicto: van 53 operaciones cerradas en 10.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
