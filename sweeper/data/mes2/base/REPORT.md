# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 15.5 de 28 | corridas: 392
- Capital inicial: $1,000.00 | valor actual: $1,081.99 | P&L: $+81.99 (+8.20%)
- Efectivo libre: $433.32 | en ordenes abiertas: $540.54 (10) | en posiciones: $108.11 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 590 colocadas, 106 llenadas, 252 tocadas sin llenarse (sorteo 30%), 222 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 35 | 98.94c | 100.00% | 90.1-100.0% | +1.06 pts | $+19.55 | 0.19 |
| deportes_previo | 37 | 98.10c | 100.00% | 90.6-100.0% | +1.90 pts | $+37.18 | 0.29 |
| otros_cierre | 26 | 99.03c | 100.00% | 87.1-100.0% | +0.97 pts | $+13.13 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 104 | 98.51c | 100.00% | 96.4-100.0% | +1.49 pts | $+81.96 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.10 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 26, 2026? |
| $54.01 | 99.5c | 99.7c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5761 | abiertas: 364 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2155 | 98.75c | 99.63% | +0.88 pts | +0.63 a +1.14 | 8 |
| cripto_cierre | tocadas | 1555 | 98.62c | 99.49% | +0.86 pts | +0.51 a +1.22 | 8 |
| deportes_previo | todas | 2782 | 98.11c | 98.51% | +0.40 pts | -0.05 a +0.85 | 43 |
| deportes_previo | tocadas | 2317 | 98.00c | 98.34% | +0.34 pts | -0.18 a +0.85 | 40 |
| otros_cierre | todas | 769 | 98.89c | 99.87% | +0.98 pts | +0.72 a +1.24 | 1 |
| otros_cierre | tocadas | 523 | 98.72c | 99.81% | +1.09 pts | +0.72 a +1.47 | 1 |
| post_fin_95_97 | todas | 55 | 96.20c | 100.00% | +3.80 pts | +3.64 a +3.97 | 0 |
| post_fin_95_97 | tocadas | 44 | 96.20c | 100.00% | +3.80 pts | +3.62 a +3.98 | 0 |
| TOTAL | todas | 5761 | 98.43c | 99.12% | +0.69 pts | +0.45 a +0.93 | 52 |
| TOTAL | tocadas | 4439 | 98.28c | 98.93% | +0.65 pts | +0.35 a +0.95 | 49 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | tocada | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET

## Veredicto

Aun no hay veredicto: van 104 operaciones cerradas en 15.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
