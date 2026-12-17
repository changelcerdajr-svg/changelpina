# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 6.7 de 28 | corridas: 151
- Capital inicial: $1,000.00 | valor actual: $1,014.43 | P&L: $+14.43 (+1.44%)
- Efectivo libre: $204.47 | en ordenes abiertas: $507.30 (10) | en posiciones: $303.64 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 246 colocadas, 29 llenadas, 46 tocadas sin llenarse (sorteo 30%), 161 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 8 | 99.09c | 100.00% | 67.6-100.0% | +0.91 pts | $+3.73 | 0.27 |
| deportes_ganador | 8 | 98.16c | 100.00% | 67.6-100.0% | +1.84 pts | $+7.50 | 0.43 |
| otros_cierre | 6 | 99.05c | 100.00% | 61.0-100.0% | +0.95 pts | $+2.89 | 0.17 |
| TOTAL | 23 | 98.69c | 100.00% | 85.7-100.0% | +1.31 pts | $+15.41 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.9c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.60 | 97.5c | 96.0c | deportes_ganador |  | Will Abha Saudi Club win on 2026-12-17? |
| $50.60 | 98.3c | 98.4c | deportes_ganador |  | Will Real Ávila CF win on 2026-12-17? |
| $50.77 | 97.1c | 97.1c | deportes_ganador |  | Will Real Ávila CF vs. Real Madrid CF end in a draw? |
| $50.76 | 98.5c | 97.9c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 17? |
| $50.73 | 97.8c | 97.8c | clima_cierre |  | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2660 | abiertas: 542 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1178 | 98.96c | 99.24% | +0.28 pts | -0.22 a +0.77 | 9 |
| clima_cierre | tocadas | 596 | 98.67c | 98.49% | -0.18 pts | -1.16 a +0.79 | 9 |
| cripto_cierre | todas | 1055 | 98.83c | 100.00% | +1.17 pts | +1.12 a +1.22 | 0 |
| cripto_cierre | tocadas | 789 | 98.72c | 100.00% | +1.28 pts | +1.22 a +1.33 | 0 |
| deportes_ganador | todas | 157 | 98.48c | 99.36% | +0.88 pts | -0.36 a +2.12 | 1 |
| deportes_ganador | tocadas | 109 | 98.34c | 100.00% | +1.66 pts | +1.53 a +1.80 | 0 |
| otros_cierre | todas | 270 | 98.92c | 100.00% | +1.08 pts | +1.01 a +1.15 | 0 |
| otros_cierre | tocadas | 167 | 98.68c | 100.00% | +1.32 pts | +1.23 a +1.40 | 0 |
| TOTAL | todas | 2660 | 98.88c | 99.62% | +0.75 pts | +0.52 a +0.98 | 10 |
| TOTAL | tocadas | 1661 | 98.68c | 99.46% | +0.78 pts | +0.43 a +1.13 | 9 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Hong Kong be 22°C on December 16?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Munich be 9°C or higher on December 16?

## Veredicto

Aun no hay veredicto: van 23 operaciones cerradas en 6.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
