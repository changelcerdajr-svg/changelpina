# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.2 de 28 | corridas: 111
- Capital inicial: $1,000.00 | valor actual: $1,021.05 | P&L: $+21.05 (+2.11%)
- Efectivo libre: $3.81 | en ordenes abiertas: $711.27 (9) | en posiciones: $303.75 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 116 colocadas, 18 llenadas, 22 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.60c | 100.00% | 56.6-100.0% | +0.40 pts | $+2.02 | 0.04 |
| deportes_previo | 6 | 97.40c | 100.00% | 61.0-100.0% | +2.60 pts | $+16.18 | 0.12 |
| otros_cierre | 4 | 99.80c | 100.00% | 51.0-100.0% | +0.20 pts | $+0.62 | 0.11 |
| TOTAL | 15 | 98.70c | 100.00% | 79.6-100.0% | +1.30 pts | $+18.82 | 0.09 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 96.8c | 100.0c | deportes_previo |  | Capitals vs. Stars: O/U 2.5 |
| $101.25 | 99.7c | 99.2c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $101.25 | 99.8c | 99.2c | otros_cierre |  | Next Gemini Hydrogen (4.1+) released by December 15, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6137 | abiertas: 1660 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1487 | 98.85c | 98.72% | -0.12 pts | -0.69 a +0.44 | 19 |
| clima_cierre | tocadas | 1406 | 98.88c | 98.65% | -0.23 pts | -0.83 a +0.37 | 19 |
| cripto_cierre | todas | 953 | 98.69c | 99.58% | +0.89 pts | +0.47 a +1.31 | 4 |
| cripto_cierre | tocadas | 877 | 98.77c | 99.54% | +0.77 pts | +0.32 a +1.23 | 4 |
| deportes_previo | todas | 3054 | 97.92c | 96.73% | -1.19 pts | -1.82 a -0.56 | 100 |
| deportes_previo | tocadas | 2997 | 97.95c | 96.73% | -1.22 pts | -1.85 a -0.58 | 98 |
| otros_cierre | todas | 621 | 99.25c | 99.52% | +0.27 pts | -0.28 a +0.81 | 3 |
| otros_cierre | tocadas | 594 | 99.25c | 99.49% | +0.24 pts | -0.32 a +0.81 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 6137 | 98.38c | 97.93% | -0.45 pts | -0.81 a -0.10 | 127 |
| TOTAL | tocadas | 5894 | 98.41c | 97.88% | -0.53 pts | -0.90 a -0.17 | 125 |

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

Aun no hay veredicto: van 15 operaciones cerradas en 5.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
