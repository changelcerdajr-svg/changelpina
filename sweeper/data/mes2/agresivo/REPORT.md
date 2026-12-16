# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.1 de 28 | corridas: 109
- Capital inicial: $1,000.00 | valor actual: $1,012.47 | P&L: $+12.47 (+1.25%)
- Efectivo libre: $0.00 | en ordenes abiertas: $609.16 (7) | en posiciones: $404.47 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 113 colocadas, 18 llenadas, 21 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.60c | 100.00% | 56.6-100.0% | +0.40 pts | $+2.02 | 0.04 |
| deportes_previo | 5 | 97.86c | 100.00% | 56.6-100.0% | +2.14 pts | $+10.99 | 0.12 |
| otros_cierre | 4 | 99.80c | 100.00% | 51.0-100.0% | +0.20 pts | $+0.62 | 0.11 |
| TOTAL | 14 | 98.98c | 100.00% | 78.5-100.0% | +1.02 pts | $+13.63 | 0.09 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $100.72 | 95.1c | 95.1c | deportes_previo |  | Stony Brook Seawolves vs. Ohio State Buckeyes |
| $101.25 | 96.8c | 96.8c | deportes_previo |  | Capitals vs. Stars: O/U 2.5 |
| $101.25 | 99.7c | 99.2c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $101.25 | 99.8c | 99.1c | otros_cierre |  | Next Gemini Hydrogen (4.1+) released by December 15, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6000 | abiertas: 1678 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1458 | 98.84c | 98.70% | -0.14 pts | -0.72 a +0.43 | 19 |
| clima_cierre | tocadas | 1378 | 98.88c | 98.62% | -0.25 pts | -0.86 a +0.35 | 19 |
| cripto_cierre | todas | 953 | 98.69c | 99.58% | +0.89 pts | +0.47 a +1.31 | 4 |
| cripto_cierre | tocadas | 877 | 98.77c | 99.54% | +0.77 pts | +0.32 a +1.23 | 4 |
| deportes_previo | todas | 3041 | 97.91c | 96.71% | -1.20 pts | -1.83 a -0.57 | 100 |
| deportes_previo | tocadas | 2984 | 97.94c | 96.72% | -1.23 pts | -1.86 a -0.59 | 98 |
| otros_cierre | todas | 526 | 99.28c | 99.43% | +0.15 pts | -0.49 a +0.79 | 3 |
| otros_cierre | tocadas | 507 | 99.27c | 99.41% | +0.13 pts | -0.53 a +0.80 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 6000 | 98.37c | 97.88% | -0.48 pts | -0.85 a -0.12 | 127 |
| TOTAL | tocadas | 5766 | 98.39c | 97.83% | -0.56 pts | -0.94 a -0.19 | 125 |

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

Aun no hay veredicto: van 14 operaciones cerradas en 5.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
