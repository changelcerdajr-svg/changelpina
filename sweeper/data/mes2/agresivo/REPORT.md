# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.8 de 28 | corridas: 153
- Capital inicial: $1,000.00 | valor actual: $948.80 | P&L: $-51.20 (-5.12%)
- Efectivo libre: $0.00 | en ordenes abiertas: $501.58 (8) | en posiciones: $450.86 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 209 colocadas, 60 llenadas, 57 tocadas sin llenarse (sorteo 30%), 84 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 12 | 98.92c | 91.23% | 64.6-98.5% | -7.69 pts | $-94.81 | 0.05 |
| deportes_previo | 25 | 97.49c | 100.00% | 86.7-100.0% | +2.51 pts | $+51.05 | 0.16 |
| otros_cierre | 16 | 99.79c | 100.00% | 80.6-100.0% | +0.21 pts | $+2.38 | 0.18 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 55 | 98.48c | 97.45% | 87.7-99.0% | -1.04 pts | $-47.56 | 0.14 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $85.78 | 99.8c | 99.5c | deportes_previo |  | Judson Eagles vs. IU Indy Jaguars |
| $94.32 | 98.9c | 98.0c | cripto_cierre |  | Amazon (AMZN) Up or Down on December 17? |
| $80.72 | 98.9c | 98.2c | cripto_cierre |  | Meta (META) Up or Down on December 17? |
| $88.79 | 99.8c | 98.0c | otros_cierre |  | Will Apple (AAPL) close above $320 on December 17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7861 | abiertas: 2500 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2088 | 98.87c | 98.71% | -0.16 pts | -0.64 a +0.32 | 27 |
| clima_cierre | tocadas | 1977 | 98.90c | 98.63% | -0.27 pts | -0.77 a +0.24 | 27 |
| cripto_cierre | todas | 1277 | 98.67c | 99.53% | +0.86 pts | +0.48 a +1.24 | 6 |
| cripto_cierre | tocadas | 1171 | 98.76c | 99.49% | +0.73 pts | +0.32 a +1.14 | 6 |
| deportes_previo | todas | 3763 | 97.93c | 97.00% | -0.93 pts | -1.48 a -0.39 | 113 |
| deportes_previo | tocadas | 3688 | 97.96c | 96.99% | -0.97 pts | -1.52 a -0.42 | 111 |
| otros_cierre | todas | 705 | 99.21c | 99.57% | +0.36 pts | -0.12 a +0.84 | 3 |
| otros_cierre | tocadas | 671 | 99.21c | 99.55% | +0.34 pts | -0.16 a +0.85 | 3 |
| post_fin_90_97 | todas | 28 | 94.31c | 96.43% | +2.12 pts | -4.96 a +9.20 | 1 |
| post_fin_90_97 | tocadas | 26 | 94.33c | 96.15% | +1.82 pts | -5.79 a +9.44 | 1 |
| TOTAL | todas | 7861 | 98.40c | 98.09% | -0.31 pts | -0.61 a -0.01 | 150 |
| TOTAL | tocadas | 7533 | 98.43c | 98.04% | -0.39 pts | -0.71 a -0.08 | 148 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.9c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.9c -> pago 0.0 | cripto_cierre | tocada | BNB Up or Down - December 10, 7:10PM-7:15PM ET

## Veredicto

Aun no hay veredicto: van 55 operaciones cerradas en 6.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
