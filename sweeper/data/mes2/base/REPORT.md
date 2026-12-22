# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 11.8 de 28 | corridas: 290
- Capital inicial: $1,000.00 | valor actual: $1,039.09 | P&L: $+39.09 (+3.91%)
- Efectivo libre: $266.02 | en ordenes abiertas: $467.09 (9) | en posiciones: $312.88 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 438 colocadas, 67 llenadas, 183 tocadas sin llenarse (sorteo 30%), 179 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 23 | 98.96c | 100.00% | 85.7-100.0% | +1.04 pts | $+12.35 | 0.20 |
| deportes_previo | 21 | 97.95c | 100.00% | 84.5-100.0% | +2.05 pts | $+22.48 | 0.27 |
| otros_cierre | 15 | 99.10c | 100.00% | 79.6-100.0% | +0.90 pts | $+6.91 | 0.24 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 61 | 98.55c | 100.00% | 94.1-100.0% | +1.45 pts | $+45.98 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.23 | 96.9c | 84.3c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $52.16 | 98.6c | 98.6c | deportes_previo |  | Alabama A&M Bulldogs vs. North Carolina State Wolfpack |
| $52.23 | 98.9c | 98.8c | deportes_previo |  | SC Braga vs. Académico de Viseu FC: O/U 7.5 |
| $52.23 | 98.2c | 98.2c | deportes_previo |  | Spread: Académico de Viseu FC (-2.5) |
| $51.95 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |
| $52.09 | 99.6c | 99.6c | otros_cierre |  | Will "Ray Gunn" be the #2 global Netflix movie this week? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4687 | abiertas: 328 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1696 | 98.76c | 99.82% | +1.06 pts | +0.86 a +1.26 | 3 |
| cripto_cierre | tocadas | 1249 | 98.64c | 99.76% | +1.12 pts | +0.85 a +1.39 | 3 |
| deportes_previo | todas | 2440 | 98.13c | 98.75% | +0.62 pts | +0.19 a +1.06 | 32 |
| deportes_previo | tocadas | 2049 | 98.03c | 98.56% | +0.53 pts | +0.02 a +1.04 | 31 |
| otros_cierre | todas | 525 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 349 | 98.66c | 100.00% | +1.34 pts | +1.28 a +1.40 | 0 |
| post_fin_95_97 | todas | 26 | 96.21c | 100.00% | +3.79 pts | +3.57 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 21 | 96.20c | 100.00% | +3.80 pts | +3.57 a +4.04 | 0 |
| TOTAL | todas | 4687 | 98.43c | 99.29% | +0.86 pts | +0.62 a +1.10 | 35 |
| TOTAL | tocadas | 3668 | 98.29c | 99.11% | +0.83 pts | +0.53 a +1.13 | 34 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | tocada | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)

## Veredicto

Aun no hay veredicto: van 61 operaciones cerradas en 11.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
