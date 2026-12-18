# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.7 de 28 | corridas: 177
- Capital inicial: $1,000.00 | valor actual: $970.91 | P&L: $-29.09 (-2.91%)
- Efectivo libre: $204.12 | en ordenes abiertas: $615.13 (14) | en posiciones: $152.32 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 286 colocadas, 34 llenadas, 62 tocadas sin llenarse (sorteo 30%), 176 expiradas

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
| $50.18 | 99.7c | 98.6c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $51.07 | 99.7c | 99.5c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |
| $51.07 | 98.8c | 98.9c | deportes_ganador |  | Will US Oberlauterbach-Eberbach win on 2026-12-18? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2996 | abiertas: 725 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1350 | 98.95c | 98.96% | +0.01 pts | -0.53 a +0.55 | 14 |
| clima_cierre | tocadas | 696 | 98.67c | 97.99% | -0.68 pts | -1.72 a +0.36 | 14 |
| cripto_cierre | todas | 1167 | 98.81c | 99.91% | +1.10 pts | +0.93 a +1.28 | 1 |
| cripto_cierre | tocadas | 857 | 98.70c | 99.88% | +1.18 pts | +0.95 a +1.42 | 1 |
| deportes_ganador | todas | 183 | 98.41c | 99.45% | +1.04 pts | -0.03 a +2.11 | 1 |
| deportes_ganador | tocadas | 133 | 98.27c | 100.00% | +1.73 pts | +1.60 a +1.85 | 0 |
| otros_cierre | todas | 296 | 98.89c | 100.00% | +1.11 pts | +1.05 a +1.18 | 0 |
| otros_cierre | tocadas | 191 | 98.66c | 100.00% | +1.34 pts | +1.27 a +1.41 | 0 |
| TOTAL | todas | 2996 | 98.86c | 99.47% | +0.61 pts | +0.35 a +0.87 | 16 |
| TOTAL | tocadas | 1877 | 98.65c | 99.20% | +0.55 pts | +0.14 a +0.95 | 15 |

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

Aun no hay veredicto: van 31 operaciones cerradas en 7.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
