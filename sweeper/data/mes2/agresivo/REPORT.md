# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 4.9 de 28 | corridas: 104
- Capital inicial: $1,000.00 | valor actual: $1,007.21 | P&L: $+7.21 (+0.72%)
- Efectivo libre: $2.13 | en ordenes abiertas: $602.04 (6) | en posiciones: $407.74 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 102 colocadas, 14 llenadas, 15 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.60c | 100.00% | 56.6-100.0% | +0.40 pts | $+2.02 | 0.04 |
| deportes_previo | 4 | 97.60c | 100.00% | 51.0-100.0% | +2.40 pts | $+9.88 | 0.11 |
| TOTAL | 9 | 98.71c | 100.00% | 70.1-100.0% | +1.29 pts | $+11.90 | 0.07 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $100.65 | 99.8c | 97.5c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 15? |
| $100.65 | 99.8c | 97.5c | otros_cierre |  | Will Microsoft (MSFT) close above $440 on December 15? |
| $100.20 | 98.9c | 98.9c | deportes_previo |  | Weber State Wildcats vs. BYU Cougars (W) |
| $99.92 | 99.8c | 99.8c | otros_cierre |  | Will Apple (AAPL) close above $340 on December 15? |
| $6.32 | 99.8c | 99.8c | otros_cierre |  | Will Microsoft (MSFT) close above $460 on December 15? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5769 | abiertas: 1736 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1346 | 98.85c | 98.81% | -0.03 pts | -0.61 a +0.54 | 16 |
| clima_cierre | tocadas | 1269 | 98.88c | 98.74% | -0.14 pts | -0.75 a +0.47 | 16 |
| cripto_cierre | todas | 928 | 98.72c | 99.57% | +0.85 pts | +0.42 a +1.28 | 4 |
| cripto_cierre | tocadas | 853 | 98.80c | 99.53% | +0.73 pts | +0.27 a +1.20 | 4 |
| deportes_previo | todas | 2976 | 97.91c | 96.64% | -1.27 pts | -1.91 a -0.62 | 100 |
| deportes_previo | tocadas | 2921 | 97.94c | 96.64% | -1.29 pts | -1.94 a -0.64 | 98 |
| otros_cierre | todas | 497 | 99.28c | 99.40% | +0.12 pts | -0.56 a +0.80 | 3 |
| otros_cierre | tocadas | 478 | 99.28c | 99.37% | +0.09 pts | -0.61 a +0.80 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 5769 | 98.36c | 97.85% | -0.51 pts | -0.88 a -0.14 | 124 |
| TOTAL | tocadas | 5541 | 98.39c | 97.80% | -0.59 pts | -0.97 a -0.21 | 122 |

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

Aun no hay veredicto: van 9 operaciones cerradas en 4.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
