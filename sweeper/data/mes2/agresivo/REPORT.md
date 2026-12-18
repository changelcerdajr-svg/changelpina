# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.1 de 28 | corridas: 162
- Capital inicial: $1,000.00 | valor actual: $861.38 | P&L: $-138.62 (-13.86%)
- Efectivo libre: $0.00 | en ordenes abiertas: $372.45 (8) | en posiciones: $490.04 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 236 colocadas, 67 llenadas, 74 tocadas sin llenarse (sorteo 30%), 87 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 14 | 98.92c | 92.36% | 68.5-98.7% | -6.56 pts | $-92.86 | 0.06 |
| deportes_previo | 28 | 97.46c | 95.77% | 82.3-99.4% | -1.69 pts | $-41.02 | 0.17 |
| otros_cierre | 17 | 99.79c | 100.00% | 81.6-100.0% | +0.21 pts | $+2.56 | 0.18 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 61 | 98.46c | 95.77% | 86.5-98.3% | -2.68 pts | $-137.51 | 0.15 |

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
| $85.85 | 99.7c | 99.4c | otros_cierre |  | Will Dune: Part Three be delayed? |
| $80.83 | 99.7c | 99.2c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 17, 2026? |
| $85.85 | 99.8c | 99.8c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 17? |
| $50.13 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $52,000 on December 17? |
| $86.13 | 99.7c | 99.7c | deportes_previo |  | Champion Christian College Tigers vs. Arkansas-Pine Bluff Golden Lions |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8171 | abiertas: 2514 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2227 | 98.86c | 98.74% | -0.12 pts | -0.58 a +0.34 | 28 |
| clima_cierre | tocadas | 2104 | 98.89c | 98.67% | -0.22 pts | -0.71 a +0.26 | 28 |
| cripto_cierre | todas | 1305 | 98.66c | 99.46% | +0.81 pts | +0.41 a +1.21 | 7 |
| cripto_cierre | tocadas | 1190 | 98.75c | 99.41% | +0.66 pts | +0.23 a +1.10 | 7 |
| deportes_previo | todas | 3892 | 97.91c | 96.92% | -1.00 pts | -1.54 a -0.46 | 120 |
| deportes_previo | tocadas | 3811 | 97.94c | 96.90% | -1.04 pts | -1.59 a -0.49 | 118 |
| otros_cierre | todas | 717 | 99.21c | 99.44% | +0.23 pts | -0.32 a +0.77 | 4 |
| otros_cierre | tocadas | 683 | 99.22c | 99.41% | +0.20 pts | -0.37 a +0.77 | 4 |
| post_fin_90_97 | todas | 30 | 94.29c | 93.33% | -0.95 pts | -9.98 a +8.07 | 2 |
| post_fin_90_97 | tocadas | 28 | 94.31c | 92.86% | -1.45 pts | -11.10 a +8.20 | 2 |
| TOTAL | todas | 8171 | 98.39c | 98.03% | -0.36 pts | -0.66 a -0.06 | 161 |
| TOTAL | tocadas | 7816 | 98.42c | 97.97% | -0.45 pts | -0.76 a -0.14 | 159 |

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

Aun no hay veredicto: van 61 operaciones cerradas en 7.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
