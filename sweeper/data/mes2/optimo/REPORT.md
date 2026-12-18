# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 7.0 de 28 | corridas: 159
- Capital inicial: $1,000.00 | valor actual: $1,021.45 | P&L: $+21.45 (+2.14%)
- Efectivo libre: $207.45 | en ordenes abiertas: $713.17 (14) | en posiciones: $100.91 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 261 colocadas, 31 llenadas, 51 tocadas sin llenarse (sorteo 30%), 165 expiradas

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
| $50.73 | 97.8c | 97.8c | clima_cierre |  | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2751 | abiertas: 590 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1242 | 98.95c | 99.11% | +0.16 pts | -0.36 a +0.68 | 11 |
| clima_cierre | tocadas | 633 | 98.67c | 98.26% | -0.40 pts | -1.42 a +0.61 | 11 |
| cripto_cierre | todas | 1073 | 98.83c | 100.00% | +1.17 pts | +1.12 a +1.22 | 0 |
| cripto_cierre | tocadas | 795 | 98.72c | 100.00% | +1.28 pts | +1.22 a +1.33 | 0 |
| deportes_ganador | todas | 164 | 98.45c | 99.39% | +0.94 pts | -0.25 a +2.13 | 1 |
| deportes_ganador | tocadas | 115 | 98.30c | 100.00% | +1.70 pts | +1.56 a +1.84 | 0 |
| otros_cierre | todas | 272 | 98.92c | 100.00% | +1.08 pts | +1.01 a +1.15 | 0 |
| otros_cierre | tocadas | 168 | 98.69c | 100.00% | +1.31 pts | +1.23 a +1.40 | 0 |
| TOTAL | todas | 2751 | 98.87c | 99.56% | +0.69 pts | +0.45 a +0.94 | 12 |
| TOTAL | tocadas | 1711 | 98.67c | 99.36% | +0.69 pts | +0.31 a +1.07 | 11 |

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

Aun no hay veredicto: van 29 operaciones cerradas en 7.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
