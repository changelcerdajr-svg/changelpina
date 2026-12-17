# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.2 de 28 | corridas: 138
- Capital inicial: $1,000.00 | valor actual: $940.04 | P&L: $-59.96 (-6.00%)
- Efectivo libre: $3.86 | en ordenes abiertas: $731.46 (10) | en posiciones: $211.56 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 179 colocadas, 45 llenadas, 46 tocadas sin llenarse (sorteo 30%), 78 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 12 | 98.92c | 91.23% | 64.6-98.5% | -7.69 pts | $-94.81 | 0.05 |
| deportes_previo | 17 | 97.47c | 100.00% | 81.6-100.0% | +2.53 pts | $+39.81 | 0.15 |
| otros_cierre | 12 | 99.80c | 100.00% | 75.7-100.0% | +0.20 pts | $+1.68 | 0.17 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 42 | 98.50c | 97.09% | 87.7-99.6% | -1.42 pts | $-53.12 | 0.12 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $6.39 | 92.0c | 0.1c | post_fin_90_97 |  | Will the highest temperature in Miami be between 72-73°F on December 16? |
| $103.92 | 99.8c | 99.7c | otros_cierre |  | Next Claude Opus (5.6+) released by December 16, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7188 | abiertas: 2258 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1867 | 98.85c | 98.77% | -0.09 pts | -0.58 a +0.41 | 23 |
| clima_cierre | tocadas | 1767 | 98.89c | 98.70% | -0.20 pts | -0.72 a +0.33 | 23 |
| cripto_cierre | todas | 1130 | 98.67c | 99.47% | +0.80 pts | +0.37 a +1.22 | 6 |
| cripto_cierre | tocadas | 1033 | 98.76c | 99.42% | +0.66 pts | +0.20 a +1.13 | 6 |
| deportes_previo | todas | 3492 | 97.92c | 96.99% | -0.93 pts | -1.50 a -0.37 | 105 |
| deportes_previo | tocadas | 3425 | 97.96c | 96.99% | -0.96 pts | -1.53 a -0.39 | 103 |
| otros_cierre | todas | 674 | 99.22c | 99.55% | +0.33 pts | -0.17 a +0.83 | 3 |
| otros_cierre | tocadas | 645 | 99.22c | 99.53% | +0.31 pts | -0.21 a +0.84 | 3 |
| post_fin_90_97 | todas | 25 | 94.22c | 96.00% | +1.78 pts | -6.16 a +9.71 | 1 |
| post_fin_90_97 | tocadas | 23 | 94.24c | 95.65% | +1.41 pts | -7.21 a +10.03 | 1 |
| TOTAL | todas | 7188 | 98.39c | 98.08% | -0.31 pts | -0.63 a +0.00 | 138 |
| TOTAL | tocadas | 6893 | 98.42c | 98.03% | -0.40 pts | -0.72 a -0.07 | 136 |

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

Aun no hay veredicto: van 42 operaciones cerradas en 6.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
