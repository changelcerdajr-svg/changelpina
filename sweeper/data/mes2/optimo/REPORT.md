# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.3 de 28 | corridas: 167
- Capital inicial: $1,000.00 | valor actual: $971.42 | P&L: $-28.58 (-2.86%)
- Efectivo libre: $176.78 | en ordenes abiertas: $642.46 (13) | en posiciones: $152.32 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 271 colocadas, 34 llenadas, 55 tocadas sin llenarse (sorteo 30%), 169 expiradas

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
| $51.07 | 99.7c | 99.5c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |
| $51.07 | 98.8c | 98.8c | deportes_ganador |  | Will US Oberlauterbach-Eberbach win on 2026-12-18? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2897 | abiertas: 547 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1286 | 98.95c | 98.99% | +0.04 pts | -0.51 a +0.58 | 13 |
| clima_cierre | tocadas | 658 | 98.67c | 98.02% | -0.64 pts | -1.70 a +0.42 | 13 |
| cripto_cierre | todas | 1133 | 98.81c | 100.00% | +1.19 pts | +1.14 a +1.24 | 0 |
| cripto_cierre | tocadas | 846 | 98.71c | 100.00% | +1.29 pts | +1.24 a +1.35 | 0 |
| deportes_ganador | todas | 182 | 98.42c | 99.45% | +1.03 pts | -0.04 a +2.10 | 1 |
| deportes_ganador | tocadas | 132 | 98.28c | 100.00% | +1.72 pts | +1.59 a +1.84 | 0 |
| otros_cierre | todas | 296 | 98.89c | 100.00% | +1.11 pts | +1.05 a +1.18 | 0 |
| otros_cierre | tocadas | 191 | 98.66c | 100.00% | +1.34 pts | +1.27 a +1.41 | 0 |
| TOTAL | todas | 2897 | 98.86c | 99.52% | +0.66 pts | +0.41 a +0.91 | 14 |
| TOTAL | tocadas | 1827 | 98.66c | 99.29% | +0.63 pts | +0.25 a +1.02 | 13 |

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

Aun no hay veredicto: van 31 operaciones cerradas en 7.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
