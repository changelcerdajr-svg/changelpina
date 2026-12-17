# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 6.2 de 28 | corridas: 138
- Capital inicial: $1,000.00 | valor actual: $1,014.28 | P&L: $+14.28 (+1.43%)
- Efectivo libre: $205.27 | en ordenes abiertas: $606.56 (12) | en posiciones: $201.98 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 224 colocadas, 24 llenadas, 37 tocadas sin llenarse (sorteo 30%), 151 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 7 | 99.00c | 100.00% | 64.6-100.0% | +1.00 pts | $+3.58 | 0.26 |
| deportes_ganador | 7 | 98.27c | 100.00% | 64.6-100.0% | +1.73 pts | $+6.15 | 0.45 |
| otros_cierre | 5 | 98.90c | 100.00% | 56.6-100.0% | +1.10 pts | $+2.79 | 0.15 |
| TOTAL | 20 | 98.65c | 100.00% | 83.9-100.0% | +1.35 pts | $+13.81 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.1c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.60 | 97.4c | 100.0c | deportes_ganador |  | Dota 2: Indonesia vs Venezuela (BO1) - IESF World Championship Group A |
| $50.60 | 97.5c | 97.6c | deportes_ganador |  | Will Abha Saudi Club win on 2026-12-17? |
| $50.60 | 98.3c | 98.1c | deportes_ganador |  | Will Real Ávila CF win on 2026-12-17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2432 | abiertas: 425 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1060 | 98.94c | 99.25% | +0.31 pts | -0.21 a +0.82 | 8 |
| clima_cierre | tocadas | 544 | 98.66c | 98.53% | -0.13 pts | -1.14 a +0.88 | 8 |
| cripto_cierre | todas | 963 | 98.82c | 100.00% | +1.18 pts | +1.13 a +1.23 | 0 |
| cripto_cierre | tocadas | 726 | 98.72c | 100.00% | +1.28 pts | +1.22 a +1.34 | 0 |
| deportes_ganador | todas | 151 | 98.47c | 99.34% | +0.86 pts | -0.43 a +2.15 | 1 |
| deportes_ganador | tocadas | 105 | 98.33c | 100.00% | +1.67 pts | +1.53 a +1.81 | 0 |
| otros_cierre | todas | 258 | 98.92c | 100.00% | +1.08 pts | +1.01 a +1.15 | 0 |
| otros_cierre | tocadas | 160 | 98.70c | 100.00% | +1.30 pts | +1.22 a +1.38 | 0 |
| TOTAL | todas | 2432 | 98.86c | 99.63% | +0.77 pts | +0.53 a +1.01 | 9 |
| TOTAL | tocadas | 1535 | 98.67c | 99.48% | +0.81 pts | +0.45 a +1.17 | 8 |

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

Aun no hay veredicto: van 20 operaciones cerradas en 6.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
