# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 4.8 de 28 | corridas: 102
- Capital inicial: $1,000.00 | valor actual: $1,002.12 | P&L: $+2.12 (+0.21%)
- Efectivo libre: $3.68 | en ordenes abiertas: $400.44 (4) | en posiciones: $602.56 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 95 colocadas, 11 llenadas, 13 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.73c | 100.00% | 43.8-100.0% | +0.27 pts | $+0.80 | 0.04 |
| deportes_previo | 2 | 97.15c | 100.00% | 34.2-100.0% | +2.85 pts | $+5.87 | 0.04 |
| TOTAL | 5 | 98.70c | 100.00% | 56.6-100.0% | +1.30 pts | $+6.67 | 0.04 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $100.00 | 96.8c | 96.5c | deportes_previo |  | Spread: Zamora CF (-1.5) |
| $100.00 | 99.3c | 99.3c | deportes_previo |  | Spread: Zamora CF (-2.5) |
| $100.63 | 98.9c | 98.9c | cripto_cierre |  | BNB Up or Down - December 15, 1:00PM-1:05PM ET |
| $100.63 | 99.9c | 99.9c | cripto_cierre |  | Solana Up or Down - December 15, 1:00PM-1:05PM ET |
| $100.65 | 99.8c | 97.5c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 15? |
| $100.65 | 99.8c | 98.0c | otros_cierre |  | Will Microsoft (MSFT) close above $440 on December 15? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5705 | abiertas: 1680 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1329 | 98.84c | 98.80% | -0.04 pts | -0.62 a +0.54 | 16 |
| clima_cierre | tocadas | 1252 | 98.87c | 98.72% | -0.15 pts | -0.77 a +0.46 | 16 |
| cripto_cierre | todas | 915 | 98.72c | 99.56% | +0.84 pts | +0.41 a +1.28 | 4 |
| cripto_cierre | tocadas | 840 | 98.81c | 99.52% | +0.72 pts | +0.25 a +1.19 | 4 |
| deportes_previo | todas | 2962 | 97.91c | 96.62% | -1.28 pts | -1.93 a -0.63 | 100 |
| deportes_previo | tocadas | 2907 | 97.93c | 96.63% | -1.31 pts | -1.96 a -0.65 | 98 |
| otros_cierre | todas | 478 | 99.32c | 99.37% | +0.05 pts | -0.65 a +0.76 | 3 |
| otros_cierre | tocadas | 461 | 99.30c | 99.35% | +0.05 pts | -0.68 a +0.78 | 3 |
| post_fin_90_97 | todas | 21 | 94.27c | 95.24% | +0.97 pts | -8.46 a +10.40 | 1 |
| post_fin_90_97 | tocadas | 19 | 94.29c | 94.74% | +0.44 pts | -9.98 a +10.86 | 1 |
| TOTAL | todas | 5705 | 98.36c | 97.83% | -0.53 pts | -0.91 a -0.16 | 124 |
| TOTAL | tocadas | 5479 | 98.39c | 97.77% | -0.61 pts | -1.00 a -0.22 | 122 |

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

Aun no hay veredicto: van 5 operaciones cerradas en 4.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
