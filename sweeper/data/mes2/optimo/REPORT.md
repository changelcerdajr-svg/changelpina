# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.2 de 28 | corridas: 166
- Capital inicial: $1,000.00 | valor actual: $971.55 | P&L: $-28.45 (-2.85%)
- Efectivo libre: $167.72 | en ordenes abiertas: $702.60 (14) | en posiciones: $101.25 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 268 colocadas, 33 llenadas, 54 tocadas sin llenarse (sorteo 30%), 167 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 2 | 97.65c | 49.75% | 9.5-90.5% | -47.90 pts | $-49.44 | 0.71 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 13 | 98.11c | 100.00% | 77.2-100.0% | +1.89 pts | $+12.64 | 0.43 |
| otros_cierre | 7 | 98.97c | 100.00% | 64.6-100.0% | +1.03 pts | $+3.66 | 0.17 |
| TOTAL | 31 | 98.53c | 96.75% | 83.8-99.4% | -1.78 pts | $-28.43 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.6c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $51.07 | 99.7c | 99.8c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2875 | abiertas: 561 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1272 | 98.95c | 98.98% | +0.03 pts | -0.52 a +0.58 | 13 |
| clima_cierre | tocadas | 648 | 98.67c | 97.99% | -0.67 pts | -1.75 a +0.40 | 13 |
| cripto_cierre | todas | 1131 | 98.81c | 100.00% | +1.19 pts | +1.14 a +1.24 | 0 |
| cripto_cierre | tocadas | 844 | 98.71c | 100.00% | +1.29 pts | +1.24 a +1.35 | 0 |
| deportes_ganador | todas | 180 | 98.43c | 99.44% | +1.01 pts | -0.07 a +2.09 | 1 |
| deportes_ganador | tocadas | 130 | 98.30c | 100.00% | +1.70 pts | +1.58 a +1.83 | 0 |
| otros_cierre | todas | 292 | 98.89c | 100.00% | +1.11 pts | +1.04 a +1.18 | 0 |
| otros_cierre | tocadas | 188 | 98.66c | 100.00% | +1.34 pts | +1.27 a +1.41 | 0 |
| TOTAL | todas | 2875 | 98.86c | 99.51% | +0.65 pts | +0.40 a +0.91 | 14 |
| TOTAL | tocadas | 1810 | 98.66c | 99.28% | +0.62 pts | +0.24 a +1.01 | 13 |

Peores casos del registro sombra:

- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Buenos Aires be 32°C on December 17?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.7c -> pago 0.0 | clima_cierre | tocada | Carolina Hurricanes vs. Utah: O/U 2.5
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)

## Veredicto

Aun no hay veredicto: van 31 operaciones cerradas en 7.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
