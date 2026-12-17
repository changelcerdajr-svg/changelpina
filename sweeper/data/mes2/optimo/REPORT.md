# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 6.7 de 28 | corridas: 150
- Capital inicial: $1,000.00 | valor actual: $1,014.66 | P&L: $+14.66 (+1.47%)
- Efectivo libre: $204.34 | en ordenes abiertas: $558.06 (11) | en posiciones: $252.86 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 243 colocadas, 27 llenadas, 46 tocadas sin llenarse (sorteo 30%), 159 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 7 | 99.00c | 100.00% | 64.6-100.0% | +1.00 pts | $+3.58 | 0.26 |
| deportes_ganador | 8 | 98.16c | 100.00% | 67.6-100.0% | +1.84 pts | $+7.50 | 0.43 |
| otros_cierre | 6 | 99.05c | 100.00% | 61.0-100.0% | +0.95 pts | $+2.89 | 0.17 |
| TOTAL | 22 | 98.64c | 100.00% | 85.1-100.0% | +1.36 pts | $+15.26 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.9c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.60 | 97.5c | 96.0c | deportes_ganador |  | Will Abha Saudi Club win on 2026-12-17? |
| $50.71 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be less than $38,000 on December 17? |
| $50.60 | 98.3c | 98.6c | deportes_ganador |  | Will Real Ávila CF win on 2026-12-17? |
| $50.76 | 98.5c | 98.5c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2586 | abiertas: 603 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1178 | 98.96c | 99.24% | +0.28 pts | -0.22 a +0.77 | 9 |
| clima_cierre | tocadas | 596 | 98.67c | 98.49% | -0.18 pts | -1.16 a +0.79 | 9 |
| cripto_cierre | todas | 986 | 98.82c | 100.00% | +1.18 pts | +1.13 a +1.23 | 0 |
| cripto_cierre | tocadas | 737 | 98.72c | 100.00% | +1.28 pts | +1.23 a +1.34 | 0 |
| deportes_ganador | todas | 157 | 98.48c | 99.36% | +0.88 pts | -0.36 a +2.12 | 1 |
| deportes_ganador | tocadas | 109 | 98.34c | 100.00% | +1.66 pts | +1.53 a +1.80 | 0 |
| otros_cierre | todas | 265 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.14 | 0 |
| otros_cierre | tocadas | 163 | 98.70c | 100.00% | +1.30 pts | +1.22 a +1.38 | 0 |
| TOTAL | todas | 2586 | 98.87c | 99.61% | +0.74 pts | +0.50 a +0.98 | 10 |
| TOTAL | tocadas | 1605 | 98.67c | 99.44% | +0.77 pts | +0.40 a +1.13 | 9 |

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

Aun no hay veredicto: van 22 operaciones cerradas en 6.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
