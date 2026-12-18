# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.3 de 28 | corridas: 168
- Capital inicial: $1,000.00 | valor actual: $861.72 | P&L: $-138.28 (-13.83%)
- Efectivo libre: $0.00 | en ordenes abiertas: $478.28 (10) | en posiciones: $385.03 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 244 colocadas, 70 llenadas, 76 tocadas sin llenarse (sorteo 30%), 88 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 16 | 99.00c | 93.06% | 71.7-98.9% | -5.94 pts | $-92.54 | 0.09 |
| deportes_previo | 28 | 97.46c | 95.77% | 82.3-99.4% | -1.69 pts | $-41.02 | 0.17 |
| otros_cierre | 19 | 99.78c | 100.00% | 83.2-100.0% | +0.22 pts | $+3.06 | 0.19 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 65 | 98.53c | 96.02% | 87.3-98.4% | -2.51 pts | $-136.69 | 0.16 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $86.13 | 99.7c | 98.8c | deportes_previo |  | Champion Christian College Tigers vs. Arkansas-Pine Bluff Golden Lions |
| $76.59 | 99.7c | 99.5c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |
| $86.10 | 98.8c | 98.5c | deportes_previo |  | Spread: Persijap Jepara (-2.5) |
| $34.95 | 97.0c | 97.0c | deportes_previo |  | PSS Sleman vs. Persijap Jepara: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8516 | abiertas: 2576 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2355 | 98.87c | 98.68% | -0.18 pts | -0.64 a +0.27 | 31 |
| clima_cierre | tocadas | 2227 | 98.90c | 98.61% | -0.29 pts | -0.77 a +0.19 | 31 |
| cripto_cierre | todas | 1358 | 98.67c | 99.48% | +0.82 pts | +0.43 a +1.20 | 7 |
| cripto_cierre | tocadas | 1237 | 98.76c | 99.43% | +0.68 pts | +0.26 a +1.10 | 7 |
| deportes_previo | todas | 4050 | 97.92c | 96.94% | -0.98 pts | -1.51 a -0.45 | 125 |
| deportes_previo | tocadas | 3961 | 97.94c | 96.92% | -1.02 pts | -1.56 a -0.49 | 123 |
| otros_cierre | todas | 723 | 99.21c | 99.45% | +0.24 pts | -0.31 a +0.78 | 4 |
| otros_cierre | tocadas | 688 | 99.22c | 99.42% | +0.20 pts | -0.37 a +0.77 | 4 |
| post_fin_90_97 | todas | 30 | 94.29c | 93.33% | -0.95 pts | -9.98 a +8.07 | 2 |
| post_fin_90_97 | tocadas | 28 | 94.31c | 92.86% | -1.45 pts | -11.10 a +8.20 | 2 |
| TOTAL | todas | 8516 | 98.40c | 98.03% | -0.37 pts | -0.66 a -0.08 | 169 |
| TOTAL | tocadas | 8141 | 98.42c | 97.96% | -0.46 pts | -0.77 a -0.16 | 167 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.3c -> pago 0.0 | clima_cierre | tocada | Will the lowest temperature in Hong Kong be 19°C on December 17?
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)

## Veredicto

Aun no hay veredicto: van 65 operaciones cerradas en 7.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
