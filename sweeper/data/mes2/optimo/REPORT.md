# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.9 de 28 | corridas: 183
- Capital inicial: $1,000.00 | valor actual: $971.39 | P&L: $-28.61 (-2.86%)
- Efectivo libre: $202.05 | en ordenes abiertas: $576.29 (13) | en posiciones: $193.38 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 295 colocadas, 36 llenadas, 66 tocadas sin llenarse (sorteo 30%), 180 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 2 | 97.65c | 49.75% | 9.5-90.5% | -47.90 pts | $-49.44 | 0.71 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 13 | 98.11c | 100.00% | 77.2-100.0% | +1.89 pts | $+12.64 | 0.43 |
| otros_cierre | 8 | 99.06c | 100.00% | 67.6-100.0% | +0.94 pts | $+3.82 | 0.22 |
| TOTAL | 32 | 98.56c | 96.85% | 84.3-99.4% | -1.71 pts | $-28.28 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.6c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $51.07 | 98.8c | 99.2c | deportes_ganador |  | Will US Oberlauterbach-Eberbach win on 2026-12-18? |
| $43.57 | 97.3c | 97.1c | clima_cierre |  | Carolina Hurricanes vs. Colorado Avalanche: O/U 2.5 |
| $48.56 | 98.3c | 98.5c | clima_cierre |  | Will the highest temperature in London be 9°C on December 19? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3126 | abiertas: 712 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1397 | 98.95c | 98.93% | -0.02 pts | -0.56 a +0.51 | 15 |
| clima_cierre | tocadas | 718 | 98.67c | 98.05% | -0.62 pts | -1.63 a +0.39 | 14 |
| cripto_cierre | todas | 1237 | 98.82c | 99.92% | +1.10 pts | +0.94 a +1.27 | 1 |
| cripto_cierre | tocadas | 912 | 98.71c | 99.89% | +1.18 pts | +0.96 a +1.40 | 1 |
| deportes_ganador | todas | 187 | 98.42c | 99.47% | +1.05 pts | +0.00 a +2.09 | 1 |
| deportes_ganador | tocadas | 135 | 98.27c | 100.00% | +1.73 pts | +1.60 a +1.85 | 0 |
| otros_cierre | todas | 305 | 98.90c | 100.00% | +1.10 pts | +1.03 a +1.17 | 0 |
| otros_cierre | tocadas | 195 | 98.67c | 100.00% | +1.33 pts | +1.25 a +1.40 | 0 |
| TOTAL | todas | 3126 | 98.86c | 99.46% | +0.59 pts | +0.34 a +0.85 | 17 |
| TOTAL | tocadas | 1960 | 98.66c | 99.23% | +0.57 pts | +0.19 a +0.96 | 15 |

Peores casos del registro sombra:

- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Seoul (Incheon) be 7°C on December 18?
- 98.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Buenos Aires be 32°C on December 17?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.7c -> pago 0.0 | clima_cierre | tocada | Carolina Hurricanes vs. Utah: O/U 2.5

## Veredicto

Aun no hay veredicto: van 32 operaciones cerradas en 7.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
