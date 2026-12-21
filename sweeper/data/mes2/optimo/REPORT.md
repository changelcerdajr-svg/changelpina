# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 10.7 de 28 | corridas: 260
- Capital inicial: $1,000.00 | valor actual: $983.21 | P&L: $-16.79 (-1.68%)
- Efectivo libre: $198.98 | en ordenes abiertas: $295.07 (6) | en posiciones: $490.57 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 397 colocadas, 60 llenadas, 111 tocadas sin llenarse (sorteo 30%), 220 expiradas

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
| $42.23 | 98.2c | 93.8c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |
| $6.61 | 99.5c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be between 110m and 130m? |
| $49.17 | 99.4c | 99.9c | deportes_ganador |  | The Hunger Games: Sunrise on the Reaping vs. Dune: Part Three Opening Weekend Bo |
| $49.23 | 97.0c | 96.8c | clima_cierre |  | Will the highest temperature in London be 8°C on December 21? |
| $49.23 | 99.7c | 99.6c | clima_cierre |  | Will the highest temperature in Warsaw be 12°C on December 21? |
| $49.23 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $38,000 and $40,000 on December 21? |
| $49.27 | 98.9c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $40,000 and $42,000 on December 21? |
| $49.27 | 98.9c | 98.9c | deportes_ganador |  | Kentucky Christian Knights vs. Morehead State Eagles |
| $48.93 | 97.9c | 97.9c | deportes_ganador |  | VMI Keydets vs. Virginia Tech Hokies |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4433 | abiertas: 539 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2066 | 98.99c | 99.03% | +0.04 pts | -0.38 a +0.46 | 20 |
| clima_cierre | tocadas | 1066 | 98.72c | 98.22% | -0.50 pts | -1.29 a +0.29 | 19 |
| cripto_cierre | todas | 1628 | 98.80c | 99.94% | +1.14 pts | +1.01 a +1.27 | 1 |
| cripto_cierre | tocadas | 1175 | 98.69c | 99.91% | +1.23 pts | +1.05 a +1.40 | 1 |
| deportes_ganador | todas | 277 | 98.41c | 99.28% | +0.86 pts | -0.14 a +1.86 | 2 |
| deportes_ganador | tocadas | 197 | 98.25c | 99.49% | +1.24 pts | +0.24 a +2.25 | 1 |
| otros_cierre | todas | 462 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 311 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 4433 | 98.87c | 99.48% | +0.61 pts | +0.40 a +0.82 | 23 |
| TOTAL | tocadas | 2749 | 98.67c | 99.24% | +0.57 pts | +0.24 a +0.89 | 21 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Seoul (Incheon) be 7°C on December 18?

## Veredicto

Aun no hay veredicto: van 49 operaciones cerradas en 10.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
