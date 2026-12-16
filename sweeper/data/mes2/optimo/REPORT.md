# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 5.9 de 28 | corridas: 130
- Capital inicial: $1,000.00 | valor actual: $1,012.03 | P&L: $+12.03 (+1.20%)
- Efectivo libre: $205.98 | en ordenes abiertas: $705.32 (14) | en posiciones: $100.40 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 215 colocadas, 19 llenadas, 34 tocadas sin llenarse (sorteo 30%), 148 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.76 | 0.28 |
| deportes_ganador | 7 | 98.27c | 100.00% | 64.6-100.0% | +1.73 pts | $+6.15 | 0.45 |
| otros_cierre | 5 | 98.90c | 100.00% | 56.6-100.0% | +1.10 pts | $+2.79 | 0.15 |
| TOTAL | 17 | 98.65c | 100.00% | 81.6-100.0% | +1.35 pts | $+11.70 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.2c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.22 | 97.5c | 99.6c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2292 | abiertas: 474 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1002 | 98.92c | 99.40% | +0.48 pts | +0.00 a +0.96 | 6 |
| clima_cierre | tocadas | 521 | 98.65c | 98.85% | +0.20 pts | -0.72 a +1.11 | 6 |
| cripto_cierre | todas | 911 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.21 | 0 |
| cripto_cierre | tocadas | 689 | 98.73c | 100.00% | +1.27 pts | +1.21 a +1.33 | 0 |
| deportes_ganador | todas | 128 | 98.50c | 99.22% | +0.72 pts | -0.80 a +2.24 | 1 |
| deportes_ganador | tocadas | 84 | 98.32c | 100.00% | +1.68 pts | +1.52 a +1.84 | 0 |
| otros_cierre | todas | 251 | 98.92c | 100.00% | +1.08 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 153 | 98.69c | 100.00% | +1.31 pts | +1.22 a +1.39 | 0 |
| TOTAL | todas | 2292 | 98.87c | 99.69% | +0.83 pts | +0.60 a +1.05 | 7 |
| TOTAL | tocadas | 1447 | 98.68c | 99.59% | +0.91 pts | +0.58 a +1.24 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 17 operaciones cerradas en 5.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
