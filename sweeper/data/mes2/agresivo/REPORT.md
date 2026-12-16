# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.0 de 28 | corridas: 107
- Capital inicial: $1,000.00 | valor actual: $1,012.52 | P&L: $+12.52 (+1.25%)
- Efectivo libre: $0.00 | en ordenes abiertas: $709.81 (8) | en posiciones: $302.71 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 110 colocadas, 16 llenadas, 19 tocadas sin llenarse (sorteo 30%), 67 expiradas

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
| $101.25 | 99.7c | 99.7c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $101.25 | 99.8c | 99.8c | otros_cierre |  | Next Gemini Hydrogen (4.1+) released by December 15, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5963 | abiertas: 1630 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1434 | 98.84c | 98.74% | -0.09 pts | -0.66 a +0.48 | 18 |
| clima_cierre | tocadas | 1355 | 98.87c | 98.67% | -0.20 pts | -0.80 a +0.40 | 18 |
| cripto_cierre | todas | 952 | 98.69c | 99.58% | +0.89 pts | +0.47 a +1.31 | 4 |
| cripto_cierre | tocadas | 876 | 98.77c | 99.54% | +0.77 pts | +0.32 a +1.22 | 4 |
| deportes_previo | todas | 3030 | 97.91c | 96.70% | -1.21 pts | -1.84 a -0.58 | 100 |
| deportes_previo | tocadas | 2974 | 97.94c | 96.70% | -1.24 pts | -1.87 a -0.60 | 98 |
| otros_cierre | todas | 525 | 99.28c | 99.43% | +0.15 pts | -0.49 a +0.79 | 3 |
| otros_cierre | tocadas | 506 | 99.28c | 99.41% | +0.13 pts | -0.54 a +0.79 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 5963 | 98.37c | 97.89% | -0.48 pts | -0.84 a -0.12 | 126 |
| TOTAL | tocadas | 5731 | 98.39c | 97.84% | -0.56 pts | -0.93 a -0.18 | 124 |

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

Aun no hay veredicto: van 13 operaciones cerradas en 5.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
