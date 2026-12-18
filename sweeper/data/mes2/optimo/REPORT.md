# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.2 de 28 | corridas: 164
- Capital inicial: $1,000.00 | valor actual: $1,014.29 | P&L: $+14.29 (+1.43%)
- Efectivo libre: $207.02 | en ordenes abiertas: $611.69 (12) | en posiciones: $202.82 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 265 colocadas, 33 llenadas, 53 tocadas sin llenarse (sorteo 30%), 167 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 12 | 98.08c | 100.00% | 75.7-100.0% | +1.92 pts | $+11.86 | 0.45 |
| otros_cierre | 7 | 98.97c | 100.00% | 64.6-100.0% | +1.03 pts | $+3.66 | 0.17 |
| TOTAL | 29 | 98.55c | 100.00% | 88.3-100.0% | +1.45 pts | $+21.53 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.6c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.83 | 98.5c | 98.5c | deportes_ganador |  | Oronde Gadsden: 2+ Touchdowns |
| $50.73 | 97.8c | 84.0c | clima_cierre |  | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $51.07 | 99.7c | 99.7c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2813 | abiertas: 590 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1261 | 98.95c | 99.05% | +0.10 pts | -0.44 a +0.63 | 12 |
| clima_cierre | tocadas | 644 | 98.67c | 98.14% | -0.53 pts | -1.57 a +0.51 | 12 |
| cripto_cierre | todas | 1090 | 98.82c | 100.00% | +1.18 pts | +1.13 a +1.23 | 0 |
| cripto_cierre | tocadas | 805 | 98.71c | 100.00% | +1.29 pts | +1.23 a +1.35 | 0 |
| deportes_ganador | todas | 172 | 98.42c | 99.42% | +0.99 pts | -0.14 a +2.13 | 1 |
| deportes_ganador | tocadas | 123 | 98.28c | 100.00% | +1.72 pts | +1.59 a +1.86 | 0 |
| otros_cierre | todas | 290 | 98.89c | 100.00% | +1.11 pts | +1.04 a +1.18 | 0 |
| otros_cierre | tocadas | 186 | 98.66c | 100.00% | +1.34 pts | +1.26 a +1.41 | 0 |
| TOTAL | todas | 2813 | 98.86c | 99.54% | +0.68 pts | +0.43 a +0.93 | 13 |
| TOTAL | tocadas | 1758 | 98.66c | 99.32% | +0.66 pts | +0.27 a +1.04 | 12 |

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

Aun no hay veredicto: van 29 operaciones cerradas en 7.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
