# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 5.2 de 28 | corridas: 112
- Capital inicial: $1,000.00 | valor actual: $1,003.86 | P&L: $+3.86 (+0.39%)
- Efectivo libre: $201.82 | en ordenes abiertas: $551.91 (11) | en posiciones: $250.98 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 182 colocadas, 14 llenadas, 18 tocadas sin llenarse (sorteo 30%), 139 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 2 | 99.20c | 100.00% | 34.2-100.0% | +0.80 pts | $+0.81 | 0.08 |
| deportes_ganador | 3 | 99.13c | 100.00% | 43.8-100.0% | +0.87 pts | $+1.32 | 0.26 |
| otros_cierre | 4 | 98.73c | 100.00% | 51.0-100.0% | +1.27 pts | $+2.59 | 0.14 |
| TOTAL | 9 | 98.97c | 100.00% | 70.1-100.0% | +1.03 pts | $+4.71 | 0.17 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 99.7c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.18 | 99.4c | 99.7c | cripto_cierre |  | Will Bitcoin reach $49,000 on December 15? |
| $50.22 | 97.5c | 95.6c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 16? |
| $50.22 | 97.2c | 97.2c | deportes_ganador |  | North Florida Ospreys vs. Texas Tech Red Raiders (W) |
| $50.18 | 97.7c | 97.7c | deportes_ganador |  | Will SBV Vitesse win on 2026-12-16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1989 | abiertas: 449 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 873 | 98.91c | 99.31% | +0.40 pts | -0.14 a +0.95 | 6 |
| clima_cierre | tocadas | 457 | 98.65c | 98.69% | +0.04 pts | -1.01 a +1.08 | 6 |
| cripto_cierre | todas | 787 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.19 | 0 |
| cripto_cierre | tocadas | 613 | 98.76c | 100.00% | +1.24 pts | +1.18 a +1.30 | 0 |
| deportes_ganador | todas | 113 | 98.50c | 99.12% | +0.61 pts | -1.11 a +2.33 | 1 |
| deportes_ganador | tocadas | 74 | 98.34c | 100.00% | +1.66 pts | +1.49 a +1.83 | 0 |
| otros_cierre | todas | 216 | 98.86c | 100.00% | +1.14 pts | +1.06 a +1.21 | 0 |
| otros_cierre | tocadas | 140 | 98.66c | 100.00% | +1.34 pts | +1.25 a +1.43 | 0 |
| TOTAL | todas | 1989 | 98.87c | 99.65% | +0.78 pts | +0.52 a +1.04 | 7 |
| TOTAL | tocadas | 1284 | 98.69c | 99.53% | +0.85 pts | +0.47 a +1.22 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 9 operaciones cerradas en 5.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
