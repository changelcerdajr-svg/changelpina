# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 9.4 de 28 | corridas: 225
- Capital inicial: $1,000.00 | valor actual: $980.69 | P&L: $-19.31 (-1.93%)
- Efectivo libre: $246.21 | en ordenes abiertas: $391.78 (8) | en posiciones: $341.89 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 358 colocadas, 51 llenadas, 94 tocadas sin llenarse (sorteo 30%), 205 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.01c | 79.01% | 37.6-96.4% | -19.00 pts | $-46.95 | 0.76 |
| cripto_cierre | 13 | 98.92c | 100.00% | 77.2-100.0% | +1.08 pts | $+7.09 | 0.20 |
| deportes_ganador | 16 | 98.07c | 100.00% | 80.6-100.0% | +1.93 pts | $+15.78 | 0.46 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 43 | 98.55c | 97.63% | 87.9-99.6% | -0.92 pts | $-20.11 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.73 | 99.8c | 99.8c | otros_cierre |  | Will Dune 3 or Avengers: Doomsday gross more on their opening weekend? |
| $48.76 | 97.7c | 98.0c | deportes_ganador |  | Will Charlton Athletic win on 2026-12-20? |
| $48.68 | 99.8c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be at least 130m? |
| $42.23 | 98.2c | 99.4c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |
| $6.61 | 99.5c | 99.8c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be between 110m and 130m? |
| $48.95 | 99.3c | 99.1c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 20? |
| $48.96 | 99.0c | 99.7c | clima_cierre |  | Will the highest temperature in Warsaw be 12°C on December 20? |
| $48.96 | 99.2c | 98.9c | clima_cierre |  | Will the highest temperature in London be 9°C on December 20? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3912 | abiertas: 492 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1801 | 98.97c | 99.00% | +0.03 pts | -0.43 a +0.48 | 18 |
| clima_cierre | tocadas | 911 | 98.69c | 98.13% | -0.55 pts | -1.43 a +0.32 | 17 |
| cripto_cierre | todas | 1447 | 98.81c | 99.93% | +1.12 pts | +0.98 a +1.27 | 1 |
| cripto_cierre | tocadas | 1064 | 98.70c | 99.91% | +1.21 pts | +1.02 a +1.40 | 1 |
| deportes_ganador | todas | 231 | 98.38c | 99.57% | +1.19 pts | +0.34 a +2.03 | 1 |
| deportes_ganador | tocadas | 176 | 98.26c | 100.00% | +1.74 pts | +1.63 a +1.84 | 0 |
| otros_cierre | todas | 433 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.21 | 0 |
| otros_cierre | tocadas | 294 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 3912 | 98.86c | 99.49% | +0.63 pts | +0.40 a +0.85 | 20 |
| TOTAL | tocadas | 2445 | 98.66c | 99.26% | +0.60 pts | +0.27 a +0.94 | 18 |

Peores casos del registro sombra:

- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Seoul (Incheon) be 7°C on December 18?
- 98.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Munich be 2°C on December 18?
- 98.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Buenos Aires be 32°C on December 17?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?

## Veredicto

Aun no hay veredicto: van 43 operaciones cerradas en 9.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
