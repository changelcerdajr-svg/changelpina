# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 5.8 de 28 | corridas: 126
- Capital inicial: $1,000.00 | valor actual: $1,007.21 | P&L: $+7.21 (+0.72%)
- Efectivo libre: $205.19 | en ordenes abiertas: $502.43 (10) | en posiciones: $299.24 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 204 colocadas, 19 llenadas, 27 tocadas sin llenarse (sorteo 30%), 148 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.76 | 0.28 |
| deportes_ganador | 3 | 99.13c | 100.00% | 43.8-100.0% | +0.87 pts | $+1.32 | 0.26 |
| otros_cierre | 5 | 98.90c | 100.00% | 56.6-100.0% | +1.10 pts | $+2.79 | 0.15 |
| TOTAL | 13 | 98.96c | 100.00% | 77.2-100.0% | +1.04 pts | $+6.87 | 0.23 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.2c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.22 | 97.5c | 99.6c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 16? |
| $50.22 | 97.2c | 97.2c | deportes_ganador |  | North Florida Ospreys vs. Texas Tech Red Raiders (W) |
| $50.18 | 97.7c | 97.8c | deportes_ganador |  | Will SBV Vitesse win on 2026-12-16? |
| $50.19 | 98.2c | 97.8c | deportes_ganador |  | Will Oud-Heverlee Leuven Women win on 2026-12-16? |
| $48.26 | 97.4c | 97.9c | deportes_ganador |  | Will FK Austria Wien win on 2026-12-16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2264 | abiertas: 469 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 982 | 98.92c | 99.39% | +0.47 pts | -0.01 a +0.96 | 6 |
| clima_cierre | tocadas | 513 | 98.65c | 98.83% | +0.18 pts | -0.75 a +1.11 | 6 |
| cripto_cierre | todas | 911 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.21 | 0 |
| cripto_cierre | tocadas | 689 | 98.73c | 100.00% | +1.27 pts | +1.21 a +1.33 | 0 |
| deportes_ganador | todas | 122 | 98.53c | 99.18% | +0.65 pts | -0.95 a +2.24 | 1 |
| deportes_ganador | tocadas | 79 | 98.36c | 100.00% | +1.64 pts | +1.48 a +1.80 | 0 |
| otros_cierre | todas | 249 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.14 | 0 |
| otros_cierre | tocadas | 151 | 98.70c | 100.00% | +1.30 pts | +1.22 a +1.39 | 0 |
| TOTAL | todas | 2264 | 98.87c | 99.69% | +0.82 pts | +0.59 a +1.05 | 7 |
| TOTAL | tocadas | 1432 | 98.68c | 99.58% | +0.90 pts | +0.57 a +1.24 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 13 operaciones cerradas en 5.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
