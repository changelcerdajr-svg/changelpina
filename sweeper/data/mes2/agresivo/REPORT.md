# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 7.0 de 28 | corridas: 159
- Capital inicial: $1,000.00 | valor actual: $861.40 | P&L: $-138.60 (-13.86%)
- Efectivo libre: $0.00 | en ordenes abiertas: $458.58 (8) | en posiciones: $403.91 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 227 colocadas, 66 llenadas, 67 tocadas sin llenarse (sorteo 30%), 86 expiradas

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
| $85.85 | 99.7c | 98.9c | otros_cierre |  | Will Dune: Part Three be delayed? |
| $80.83 | 99.7c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 17, 2026? |
| $85.85 | 99.8c | 99.8c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 17? |
| $50.13 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $52,000 on December 17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 8104 | abiertas: 2463 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2210 | 98.87c | 98.73% | -0.13 pts | -0.59 a +0.33 | 28 |
| clima_cierre | tocadas | 2091 | 98.90c | 98.66% | -0.24 pts | -0.72 a +0.25 | 28 |
| cripto_cierre | todas | 1285 | 98.67c | 99.53% | +0.86 pts | +0.48 a +1.24 | 6 |
| cripto_cierre | tocadas | 1177 | 98.76c | 99.49% | +0.73 pts | +0.32 a +1.14 | 6 |
| deportes_previo | todas | 3862 | 97.92c | 96.94% | -0.97 pts | -1.51 a -0.43 | 118 |
| deportes_previo | tocadas | 3785 | 97.94c | 96.94% | -1.01 pts | -1.55 a -0.46 | 116 |
| otros_cierre | todas | 717 | 99.21c | 99.44% | +0.23 pts | -0.32 a +0.77 | 4 |
| otros_cierre | tocadas | 683 | 99.22c | 99.41% | +0.20 pts | -0.37 a +0.77 | 4 |
| post_fin_90_97 | todas | 30 | 94.29c | 93.33% | -0.95 pts | -9.98 a +8.07 | 2 |
| post_fin_90_97 | tocadas | 28 | 94.31c | 92.86% | -1.45 pts | -11.10 a +8.20 | 2 |
| TOTAL | todas | 8104 | 98.40c | 98.05% | -0.35 pts | -0.64 a -0.05 | 158 |
| TOTAL | tocadas | 7764 | 98.42c | 97.99% | -0.43 pts | -0.74 a -0.12 | 156 |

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

Aun no hay veredicto: van 61 operaciones cerradas en 7.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
