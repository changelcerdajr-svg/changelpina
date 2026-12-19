# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 8.0 de 28 | corridas: 186
- Capital inicial: $1,000.00 | valor actual: $972.56 | P&L: $-27.44 (-2.74%)
- Efectivo libre: $194.62 | en ordenes abiertas: $634.05 (15) | en posiciones: $143.20 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 302 colocadas, 36 llenadas, 67 tocadas sin llenarse (sorteo 30%), 184 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 2 | 97.65c | 49.75% | 9.5-90.5% | -47.90 pts | $-49.44 | 0.71 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 13 | 98.11c | 100.00% | 77.2-100.0% | +1.89 pts | $+12.64 | 0.43 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 33 | 98.60c | 96.94% | 84.7-99.5% | -1.65 pts | $-28.13 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.07 | 98.8c | 99.2c | deportes_ganador |  | Will US Oberlauterbach-Eberbach win on 2026-12-18? |
| $43.57 | 97.3c | 97.1c | clima_cierre |  | Carolina Hurricanes vs. Colorado Avalanche: O/U 2.5 |
| $48.56 | 98.3c | 99.4c | clima_cierre |  | Will the highest temperature in London be 9°C on December 19? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3295 | abiertas: 561 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1462 | 98.96c | 98.91% | -0.06 pts | -0.59 a +0.47 | 16 |
| clima_cierre | tocadas | 743 | 98.68c | 97.98% | -0.70 pts | -1.70 a +0.31 | 15 |
| cripto_cierre | todas | 1248 | 98.82c | 99.92% | +1.10 pts | +0.94 a +1.27 | 1 |
| cripto_cierre | tocadas | 917 | 98.71c | 99.89% | +1.18 pts | +0.96 a +1.40 | 1 |
| deportes_ganador | todas | 193 | 98.43c | 99.48% | +1.06 pts | +0.04 a +2.07 | 1 |
| deportes_ganador | tocadas | 141 | 98.29c | 100.00% | +1.71 pts | +1.59 a +1.83 | 0 |
| otros_cierre | todas | 392 | 98.87c | 100.00% | +1.13 pts | +1.07 a +1.19 | 0 |
| otros_cierre | tocadas | 269 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| TOTAL | todas | 3295 | 98.86c | 99.45% | +0.59 pts | +0.34 a +0.84 | 18 |
| TOTAL | tocadas | 2070 | 98.67c | 99.23% | +0.56 pts | +0.18 a +0.94 | 16 |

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

Aun no hay veredicto: van 33 operaciones cerradas en 8.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
