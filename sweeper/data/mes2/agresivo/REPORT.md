# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.8 de 28 | corridas: 126
- Capital inicial: $1,000.00 | valor actual: $1,035.91 | P&L: $+35.91 (+3.59%)
- Efectivo libre: $0.00 | en ordenes abiertas: $616.04 (7) | en posiciones: $420.23 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 154 colocadas, 35 llenadas, 37 tocadas sin llenarse (sorteo 30%), 75 expiradas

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
| $103.56 | 96.3c | 96.3c | deportes_previo |  | Spread: Sunderland AFC (-2.5) |
| $103.56 | 99.8c | 99.8c | otros_cierre |  | Will Apple (AAPL) close above $320 on December 16? |
| $103.56 | 99.8c | 99.8c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 16? |
| $8.30 | 99.8c | 99.8c | otros_cierre |  | Will Microsoft (MSFT) close above $410 on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6683 | abiertas: 2248 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1698 | 98.85c | 98.88% | +0.03 pts | -0.46 a +0.53 | 19 |
| clima_cierre | tocadas | 1609 | 98.89c | 98.82% | -0.07 pts | -0.59 a +0.45 | 19 |
| cripto_cierre | todas | 1095 | 98.69c | 99.45% | +0.76 pts | +0.32 a +1.20 | 6 |
| cripto_cierre | tocadas | 1010 | 98.77c | 99.41% | +0.64 pts | +0.17 a +1.12 | 6 |
| deportes_previo | todas | 3215 | 97.93c | 96.80% | -1.13 pts | -1.74 a -0.53 | 103 |
| deportes_previo | tocadas | 3156 | 97.96c | 96.80% | -1.16 pts | -1.77 a -0.55 | 101 |
| otros_cierre | todas | 652 | 99.24c | 99.54% | +0.30 pts | -0.22 a +0.82 | 3 |
| otros_cierre | tocadas | 624 | 99.24c | 99.52% | +0.28 pts | -0.26 a +0.82 | 3 |
| post_fin_90_97 | todas | 23 | 94.20c | 95.65% | +1.45 pts | -7.17 a +10.07 | 1 |
| post_fin_90_97 | tocadas | 21 | 94.22c | 95.24% | +1.02 pts | -8.42 a +10.45 | 1 |
| TOTAL | todas | 6683 | 98.40c | 98.02% | -0.38 pts | -0.71 a -0.05 | 132 |
| TOTAL | tocadas | 6420 | 98.43c | 97.98% | -0.46 pts | -0.80 a -0.11 | 130 |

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

Aun no hay veredicto: van 30 operaciones cerradas en 5.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
