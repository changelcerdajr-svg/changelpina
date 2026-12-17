# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.9 de 28 | corridas: 156
- Capital inicial: $1,000.00 | valor actual: $858.48 | P&L: $-141.52 (-14.15%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $577.77 (8) | en posiciones: $376.79 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 217 colocadas, 62 llenadas, 62 tocadas sin llenarse (sorteo 30%), 85 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 14 | 98.92c | 92.36% | 68.5-98.7% | -6.56 pts | $-92.86 | 0.06 |
| deportes_previo | 25 | 97.49c | 100.00% | 86.7-100.0% | +2.51 pts | $+51.05 | 0.16 |
| otros_cierre | 17 | 99.79c | 100.00% | 81.6-100.0% | +0.21 pts | $+2.56 | 0.18 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 58 | 98.53c | 97.59% | 88.3-99.0% | -0.93 pts | $-45.44 | 0.14 |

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
| $94.88 | 97.3c | 96.7c | deportes_previo |  | Will CD Tondela win on 2026-12-17? |
| $94.88 | 95.0c | 0.1c | deportes_previo |  | CD Tondela leading at halftime? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7938 | abiertas: 2543 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2137 | 98.87c | 98.74% | -0.13 pts | -0.60 a +0.34 | 27 |
| clima_cierre | tocadas | 2023 | 98.90c | 98.67% | -0.24 pts | -0.73 a +0.26 | 27 |
| cripto_cierre | todas | 1282 | 98.67c | 99.53% | +0.86 pts | +0.48 a +1.24 | 6 |
| cripto_cierre | tocadas | 1176 | 98.76c | 99.49% | +0.73 pts | +0.32 a +1.14 | 6 |
| deportes_previo | todas | 3777 | 97.93c | 97.01% | -0.92 pts | -1.46 a -0.38 | 113 |
| deportes_previo | tocadas | 3702 | 97.96c | 97.00% | -0.96 pts | -1.50 a -0.41 | 111 |
| otros_cierre | todas | 713 | 99.22c | 99.44% | +0.22 pts | -0.33 a +0.77 | 4 |
| otros_cierre | tocadas | 679 | 99.22c | 99.41% | +0.19 pts | -0.38 a +0.77 | 4 |
| post_fin_90_97 | todas | 29 | 94.37c | 96.55% | +2.19 pts | -4.64 a +9.02 | 1 |
| post_fin_90_97 | tocadas | 27 | 94.39c | 96.30% | +1.90 pts | -5.43 a +9.23 | 1 |
| TOTAL | todas | 7938 | 98.40c | 98.10% | -0.31 pts | -0.61 a -0.01 | 151 |
| TOTAL | tocadas | 7607 | 98.43c | 98.04% | -0.39 pts | -0.70 a -0.08 | 149 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.9c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET

## Veredicto

Aun no hay veredicto: van 58 operaciones cerradas en 6.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
