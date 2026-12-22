# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 11.3 de 28 | corridas: 277
- Capital inicial: $1,000.00 | valor actual: $1,038.97 | P&L: $+38.97 (+3.90%)
- Efectivo libre: $363.40 | en ordenes abiertas: $518.13 (10) | en posiciones: $155.49 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 406 colocadas, 55 llenadas, 165 tocadas sin llenarse (sorteo 30%), 176 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 19 | 99.04c | 100.00% | 83.2-100.0% | +0.96 pts | $+9.43 | 0.22 |
| deportes_previo | 18 | 98.00c | 100.00% | 82.4-100.0% | +2.00 pts | $+18.76 | 0.29 |
| otros_cierre | 14 | 99.06c | 100.00% | 78.5-100.0% | +0.94 pts | $+6.75 | 0.22 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 52 | 98.62c | 100.00% | 93.1-100.0% | +1.38 pts | $+37.03 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.77 | 96.0c | 99.6c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 70°F and 71°F on December 21? |
| $51.77 | 99.7c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 21, 2026? |
| $51.95 | 99.6c | 99.6c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4565 | abiertas: 253 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1609 | 98.76c | 99.81% | +1.05 pts | +0.84 a +1.27 | 3 |
| cripto_cierre | tocadas | 1195 | 98.64c | 99.75% | +1.11 pts | +0.82 a +1.39 | 3 |
| deportes_previo | todas | 2415 | 98.13c | 98.74% | +0.61 pts | +0.17 a +1.05 | 32 |
| deportes_previo | tocadas | 2031 | 98.03c | 98.55% | +0.51 pts | -0.00 a +1.03 | 31 |
| otros_cierre | todas | 517 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 344 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 24 | 96.27c | 100.00% | +3.73 pts | +3.52 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 20 | 96.20c | 100.00% | +3.80 pts | +3.55 a +4.04 | 0 |
| TOTAL | todas | 4565 | 98.42c | 99.27% | +0.84 pts | +0.60 a +1.09 | 35 |
| TOTAL | tocadas | 3590 | 98.29c | 99.09% | +0.81 pts | +0.50 a +1.11 | 34 |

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

Aun no hay veredicto: van 52 operaciones cerradas en 11.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
