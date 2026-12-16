# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.9 de 28 | corridas: 128
- Capital inicial: $1,000.00 | valor actual: $1,032.99 | P&L: $+32.99 (+3.30%)
- Efectivo libre: $0.00 | en ordenes abiertas: $407.89 (4) | en posiciones: $628.38 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 157 colocadas, 38 llenadas, 40 tocadas sin llenarse (sorteo 30%), 75 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 8 | 99.40c | 100.00% | 67.6-100.0% | +0.60 pts | $+4.95 | 0.04 |
| deportes_previo | 13 | 97.42c | 100.00% | 77.2-100.0% | +2.58 pts | $+29.89 | 0.15 |
| otros_cierre | 8 | 99.80c | 100.00% | 67.6-100.0% | +0.20 pts | $+1.23 | 0.20 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 30 | 98.62c | 100.00% | 88.6-100.0% | +1.38 pts | $+36.27 | 0.13 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $103.56 | 96.3c | 98.3c | deportes_previo |  | Spread: Sunderland AFC (-2.5) |
| $93.87 | 97.7c | 94.2c | deportes_previo |  | Will SBV Vitesse win on 2026-12-16? |
| $103.56 | 99.8c | 100.0c | otros_cierre |  | Will Apple (AAPL) close above $320 on December 16? |
| $103.56 | 99.8c | 95.9c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 16? |
| $8.30 | 99.8c | 100.0c | otros_cierre |  | Will Microsoft (MSFT) close above $410 on December 16? |
| $103.45 | 97.9c | 100.0c | cripto_cierre |  | Google (GOOGL) Up or Down on December 16? |
| $10.83 | 99.8c | 99.8c | otros_cierre |  | Will Amazon (AMZN) close above $245 on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6759 | abiertas: 2274 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1713 | 98.85c | 98.89% | +0.04 pts | -0.45 a +0.53 | 19 |
| clima_cierre | tocadas | 1624 | 98.89c | 98.83% | -0.06 pts | -0.58 a +0.46 | 19 |
| cripto_cierre | todas | 1106 | 98.68c | 99.46% | +0.78 pts | +0.34 a +1.22 | 6 |
| cripto_cierre | tocadas | 1018 | 98.76c | 99.41% | +0.65 pts | +0.18 a +1.12 | 6 |
| deportes_previo | todas | 3261 | 97.93c | 96.84% | -1.09 pts | -1.69 a -0.49 | 103 |
| deportes_previo | tocadas | 3200 | 97.96c | 96.84% | -1.12 pts | -1.72 a -0.51 | 101 |
| otros_cierre | todas | 656 | 99.24c | 99.54% | +0.30 pts | -0.21 a +0.82 | 3 |
| otros_cierre | tocadas | 628 | 99.24c | 99.52% | +0.28 pts | -0.25 a +0.82 | 3 |
| post_fin_90_97 | todas | 23 | 94.20c | 95.65% | +1.45 pts | -7.17 a +10.07 | 1 |
| post_fin_90_97 | tocadas | 21 | 94.22c | 95.24% | +1.02 pts | -8.42 a +10.45 | 1 |
| TOTAL | todas | 6759 | 98.40c | 98.05% | -0.35 pts | -0.68 a -0.03 | 132 |
| TOTAL | tocadas | 6491 | 98.43c | 98.00% | -0.43 pts | -0.77 a -0.09 | 130 |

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

Aun no hay veredicto: van 30 operaciones cerradas en 5.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
