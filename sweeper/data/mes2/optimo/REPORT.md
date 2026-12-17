# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 6.6 de 28 | corridas: 148
- Capital inicial: $1,000.00 | valor actual: $1,015.21 | P&L: $+15.21 (+1.52%)
- Efectivo libre: $204.26 | en ordenes abiertas: $558.09 (11) | en posiciones: $252.81 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 241 colocadas, 26 llenadas, 45 tocadas sin llenarse (sorteo 30%), 159 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 7 | 99.00c | 100.00% | 64.6-100.0% | +1.00 pts | $+3.58 | 0.26 |
| deportes_ganador | 8 | 98.16c | 100.00% | 67.6-100.0% | +1.84 pts | $+7.50 | 0.43 |
| otros_cierre | 5 | 98.90c | 100.00% | 56.6-100.0% | +1.10 pts | $+2.79 | 0.15 |
| TOTAL | 21 | 98.59c | 100.00% | 84.5-100.0% | +1.41 pts | $+15.16 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.9c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.71 | 99.8c | 100.0c | otros_cierre |  | Will the ECB announce a 25 bps increase at the December 2026 meeting? |
| $50.60 | 97.5c | 97.4c | deportes_ganador |  | Will Abha Saudi Club win on 2026-12-17? |
| $50.71 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be less than $38,000 on December 17? |
| $50.60 | 98.3c | 98.2c | deportes_ganador |  | Will Real Ávila CF win on 2026-12-17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2518 | abiertas: 591 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1116 | 98.95c | 99.28% | +0.34 pts | -0.15 a +0.83 | 8 |
| clima_cierre | tocadas | 569 | 98.67c | 98.59% | -0.07 pts | -1.03 a +0.89 | 8 |
| cripto_cierre | todas | 982 | 98.82c | 100.00% | +1.18 pts | +1.13 a +1.23 | 0 |
| cripto_cierre | tocadas | 734 | 98.72c | 100.00% | +1.28 pts | +1.23 a +1.34 | 0 |
| deportes_ganador | todas | 157 | 98.48c | 99.36% | +0.88 pts | -0.36 a +2.12 | 1 |
| deportes_ganador | tocadas | 109 | 98.34c | 100.00% | +1.66 pts | +1.53 a +1.80 | 0 |
| otros_cierre | todas | 263 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 163 | 98.70c | 100.00% | +1.30 pts | +1.22 a +1.38 | 0 |
| TOTAL | todas | 2518 | 98.87c | 99.64% | +0.78 pts | +0.54 a +1.01 | 9 |
| TOTAL | tocadas | 1575 | 98.67c | 99.49% | +0.82 pts | +0.47 a +1.17 | 8 |

Peores casos del registro sombra:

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

Aun no hay veredicto: van 21 operaciones cerradas en 6.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
