# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.9 de 28 | corridas: 129
- Capital inicial: $1,000.00 | valor actual: $1,039.20 | P&L: $+39.20 (+3.92%)
- Efectivo libre: $0.00 | en ordenes abiertas: $744.65 (10) | en posiciones: $298.27 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 164 colocadas, 39 llenadas, 40 tocadas sin llenarse (sorteo 30%), 75 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 9 | 99.23c | 100.00% | 70.1-100.0% | +0.77 pts | $+7.17 | 0.05 |
| deportes_previo | 14 | 97.32c | 100.00% | 78.5-100.0% | +2.68 pts | $+33.87 | 0.15 |
| otros_cierre | 12 | 99.80c | 100.00% | 75.7-100.0% | +0.20 pts | $+1.68 | 0.17 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 36 | 98.60c | 100.00% | 90.4-100.0% | +1.40 pts | $+42.92 | 0.13 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $93.87 | 97.7c | 94.2c | deportes_previo |  | Will SBV Vitesse win on 2026-12-16? |
| $103.15 | 99.1c | 99.1c | cripto_cierre |  | Hyperliquid Up or Down - December 16, 4:00PM-4:05PM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6812 | abiertas: 2261 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1742 | 98.85c | 98.91% | +0.06 pts | -0.43 a +0.54 | 19 |
| clima_cierre | tocadas | 1652 | 98.89c | 98.85% | -0.04 pts | -0.55 a +0.46 | 19 |
| cripto_cierre | todas | 1106 | 98.68c | 99.46% | +0.78 pts | +0.34 a +1.22 | 6 |
| cripto_cierre | tocadas | 1018 | 98.76c | 99.41% | +0.65 pts | +0.18 a +1.12 | 6 |
| deportes_previo | todas | 3271 | 97.93c | 96.85% | -1.08 pts | -1.68 a -0.49 | 103 |
| deportes_previo | tocadas | 3210 | 97.96c | 96.85% | -1.11 pts | -1.71 a -0.51 | 101 |
| otros_cierre | todas | 670 | 99.22c | 99.55% | +0.33 pts | -0.17 a +0.84 | 3 |
| otros_cierre | tocadas | 642 | 99.22c | 99.53% | +0.31 pts | -0.21 a +0.84 | 3 |
| post_fin_90_97 | todas | 23 | 94.20c | 95.65% | +1.45 pts | -7.17 a +10.07 | 1 |
| post_fin_90_97 | tocadas | 21 | 94.22c | 95.24% | +1.02 pts | -8.42 a +10.45 | 1 |
| TOTAL | todas | 6812 | 98.40c | 98.06% | -0.34 pts | -0.67 a -0.02 | 132 |
| TOTAL | tocadas | 6543 | 98.43c | 98.01% | -0.42 pts | -0.75 a -0.08 | 130 |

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

Aun no hay veredicto: van 36 operaciones cerradas en 5.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
