# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 4.9 de 28 | corridas: 105
- Capital inicial: $1,000.00 | valor actual: $1,012.52 | P&L: $+12.52 (+1.25%)
- Efectivo libre: $0.00 | en ordenes abiertas: $912.32 (10) | en posiciones: $100.20 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 107 colocadas, 14 llenadas, 16 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.60c | 100.00% | 56.6-100.0% | +0.40 pts | $+2.02 | 0.04 |
| deportes_previo | 4 | 97.60c | 100.00% | 51.0-100.0% | +2.40 pts | $+9.88 | 0.11 |
| otros_cierre | 4 | 99.80c | 100.00% | 51.0-100.0% | +0.20 pts | $+0.62 | 0.11 |
| TOTAL | 13 | 98.99c | 100.00% | 77.2-100.0% | +1.01 pts | $+12.52 | 0.08 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $100.20 | 98.9c | 98.9c | deportes_previo |  | Weber State Wildcats vs. BYU Cougars (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5823 | abiertas: 1708 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1369 | 98.85c | 98.83% | -0.02 pts | -0.58 a +0.55 | 16 |
| clima_cierre | tocadas | 1291 | 98.88c | 98.76% | -0.12 pts | -0.72 a +0.48 | 16 |
| cripto_cierre | todas | 932 | 98.71c | 99.57% | +0.86 pts | +0.44 a +1.29 | 4 |
| cripto_cierre | tocadas | 856 | 98.79c | 99.53% | +0.74 pts | +0.28 a +1.20 | 4 |
| deportes_previo | todas | 2992 | 97.91c | 96.66% | -1.25 pts | -1.89 a -0.61 | 100 |
| deportes_previo | tocadas | 2937 | 97.94c | 96.66% | -1.27 pts | -1.92 a -0.63 | 98 |
| otros_cierre | todas | 508 | 99.27c | 99.41% | +0.14 pts | -0.53 a +0.80 | 3 |
| otros_cierre | tocadas | 489 | 99.27c | 99.39% | +0.12 pts | -0.57 a +0.80 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 5823 | 98.36c | 97.87% | -0.49 pts | -0.86 a -0.12 | 124 |
| TOTAL | tocadas | 5593 | 98.39c | 97.82% | -0.57 pts | -0.95 a -0.19 | 122 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.9c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.9c -> pago 0.0 | cripto_cierre | tocada | BNB Up or Down - December 10, 7:10PM-7:15PM ET
- 98.9c -> pago 0.0 | deportes_previo | tocada | Kevin Durant: Assists O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Gui Santos: Assists O/U 5.5

## Veredicto

Aun no hay veredicto: van 13 operaciones cerradas en 4.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
