# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.2 de 28 | corridas: 165
- Capital inicial: $1,000.00 | valor actual: $1,015.01 | P&L: $+15.01 (+1.50%)
- Efectivo libre: $208.81 | en ordenes abiertas: $661.50 (13) | en posiciones: $151.98 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 266 colocadas, 33 llenadas, 53 tocadas sin llenarse (sorteo 30%), 167 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 13 | 98.11c | 100.00% | 77.2-100.0% | +1.89 pts | $+12.64 | 0.43 |
| otros_cierre | 7 | 98.97c | 100.00% | 64.6-100.0% | +1.03 pts | $+3.66 | 0.17 |
| TOTAL | 30 | 98.55c | 100.00% | 88.6-100.0% | +1.45 pts | $+22.30 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.6c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.73 | 97.8c | 84.0c | clima_cierre |  | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $51.07 | 99.7c | 99.6c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2824 | abiertas: 600 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1261 | 98.95c | 99.05% | +0.10 pts | -0.44 a +0.63 | 12 |
| clima_cierre | tocadas | 644 | 98.67c | 98.14% | -0.53 pts | -1.57 a +0.51 | 12 |
| cripto_cierre | todas | 1093 | 98.82c | 100.00% | +1.18 pts | +1.13 a +1.23 | 0 |
| cripto_cierre | tocadas | 806 | 98.71c | 100.00% | +1.29 pts | +1.23 a +1.35 | 0 |
| deportes_ganador | todas | 178 | 98.43c | 99.44% | +1.01 pts | -0.09 a +2.10 | 1 |
| deportes_ganador | tocadas | 128 | 98.29c | 100.00% | +1.71 pts | +1.58 a +1.84 | 0 |
| otros_cierre | todas | 292 | 98.89c | 100.00% | +1.11 pts | +1.04 a +1.18 | 0 |
| otros_cierre | tocadas | 188 | 98.66c | 100.00% | +1.34 pts | +1.27 a +1.41 | 0 |
| TOTAL | todas | 2824 | 98.86c | 99.54% | +0.68 pts | +0.43 a +0.93 | 13 |
| TOTAL | tocadas | 1766 | 98.66c | 99.32% | +0.66 pts | +0.28 a +1.04 | 12 |

Peores casos del registro sombra:

- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Buenos Aires be 32°C on December 17?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Hong Kong be 22°C on December 16?

## Veredicto

Aun no hay veredicto: van 30 operaciones cerradas en 7.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
