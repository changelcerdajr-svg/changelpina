# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 8.9 de 28 | corridas: 212
- Capital inicial: $1,000.00 | valor actual: $978.25 | P&L: $-21.75 (-2.17%)
- Efectivo libre: $198.25 | en ordenes abiertas: $542.70 (12) | en posiciones: $236.86 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 338 colocadas, 44 llenadas, 83 tocadas sin llenarse (sorteo 30%), 199 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 3 | 97.55c | 64.90% | 20.8-93.9% | -32.65 pts | $-48.23 | 0.61 |
| cripto_cierre | 11 | 98.88c | 100.00% | 74.1-100.0% | +1.12 pts | $+6.30 | 0.22 |
| deportes_ganador | 16 | 98.07c | 100.00% | 80.6-100.0% | +1.93 pts | $+15.78 | 0.46 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 39 | 98.51c | 97.39% | 86.8-99.5% | -1.11 pts | $-22.18 | 0.41 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.56 | 98.3c | 99.4c | clima_cierre |  | Will the highest temperature in London be 9°C on December 19? |
| $48.63 | 99.1c | 98.2c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 19? |
| $48.76 | 97.7c | 96.9c | deportes_ganador |  | Will Charlton Athletic win on 2026-12-20? |
| $48.68 | 99.8c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be at least 130m? |
| $42.23 | 98.2c | 99.9c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3714 | abiertas: 529 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1681 | 98.97c | 98.93% | -0.04 pts | -0.53 a +0.45 | 18 |
| clima_cierre | tocadas | 855 | 98.68c | 98.01% | -0.67 pts | -1.60 a +0.26 | 17 |
| cripto_cierre | todas | 1391 | 98.81c | 99.93% | +1.12 pts | +0.97 a +1.27 | 1 |
| cripto_cierre | tocadas | 1026 | 98.70c | 99.90% | +1.20 pts | +1.00 a +1.40 | 1 |
| deportes_ganador | todas | 213 | 98.38c | 99.53% | +1.15 pts | +0.23 a +2.06 | 1 |
| deportes_ganador | tocadas | 161 | 98.25c | 100.00% | +1.75 pts | +1.63 a +1.86 | 0 |
| otros_cierre | todas | 429 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 292 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 3714 | 98.86c | 99.46% | +0.60 pts | +0.36 a +0.83 | 20 |
| TOTAL | tocadas | 2334 | 98.66c | 99.23% | +0.57 pts | +0.22 a +0.93 | 18 |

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

Aun no hay veredicto: van 39 operaciones cerradas en 8.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
