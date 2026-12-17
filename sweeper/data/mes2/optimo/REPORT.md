# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 6.9 de 28 | corridas: 158
- Capital inicial: $1,000.00 | valor actual: $1,020.88 | P&L: $+20.88 (+2.09%)
- Efectivo libre: $208.25 | en ordenes abiertas: $660.98 (13) | en posiciones: $151.63 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 255 colocadas, 31 llenadas, 49 tocadas sin llenarse (sorteo 30%), 162 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 11 | 98.02c | 100.00% | 74.1-100.0% | +1.98 pts | $+11.19 | 0.47 |
| otros_cierre | 7 | 98.97c | 100.00% | 64.6-100.0% | +1.03 pts | $+3.66 | 0.17 |
| TOTAL | 28 | 98.55c | 100.00% | 87.9-100.0% | +1.45 pts | $+20.86 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.6c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.72 | 98.7c | 98.7c | deportes_ganador |  | Judson Eagles vs. IU Indy Jaguars |
| $50.73 | 97.8c | 98.0c | clima_cierre |  | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2719 | abiertas: 599 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1219 | 98.96c | 99.10% | +0.14 pts | -0.39 a +0.67 | 11 |
| clima_cierre | tocadas | 620 | 98.67c | 98.23% | -0.45 pts | -1.48 a +0.59 | 11 |
| cripto_cierre | todas | 1068 | 98.83c | 100.00% | +1.17 pts | +1.12 a +1.22 | 0 |
| cripto_cierre | tocadas | 792 | 98.72c | 100.00% | +1.28 pts | +1.22 a +1.34 | 0 |
| deportes_ganador | todas | 161 | 98.47c | 99.38% | +0.91 pts | -0.30 a +2.12 | 1 |
| deportes_ganador | tocadas | 112 | 98.32c | 100.00% | +1.68 pts | +1.54 a +1.82 | 0 |
| otros_cierre | todas | 271 | 98.92c | 100.00% | +1.08 pts | +1.01 a +1.15 | 0 |
| otros_cierre | tocadas | 167 | 98.68c | 100.00% | +1.32 pts | +1.23 a +1.40 | 0 |
| TOTAL | todas | 2719 | 98.87c | 99.56% | +0.68 pts | +0.44 a +0.93 | 12 |
| TOTAL | tocadas | 1691 | 98.67c | 99.35% | +0.68 pts | +0.29 a +1.06 | 11 |

Peores casos del registro sombra:

- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Hong Kong be 22°C on December 16?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 28 operaciones cerradas en 6.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
