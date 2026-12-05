# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 22.4 de 28 | corridas: 544
- Capital inicial: $1,000.00 | valor actual: $896.86 | P&L: $-103.14 (-10.31%)
- Efectivo libre: $3.95 | en ordenes abiertas: $241.86 (3) | en posiciones: $694.64 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 1094 colocadas, 474 llenadas, 486 tocadas sin llenarse (sorteo 30%), 131 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 116 | 98.84c | 100.00% | 96.8-100.0% | +1.16 pts | $+89.91 | 0.15 |
| deportes_previo | 253 | 97.98c | 96.92% | 94.9-98.9% | -1.05 pts | $-201.97 | 0.23 |
| otros_cierre | 83 | 99.49c | 100.00% | 95.6-100.0% | +0.51 pts | $+28.34 | 0.89 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 464 | 98.41c | 98.24% | 97.2-99.4% | -0.17 pts | $-59.55 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-99.67 | 97.3c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |
| $-98.93 | 97.3c | 0.0 | deportes_previo | Spread: Kuwait (-2.5) |
| $-95.89 | 97.4c | 0.0 | deportes_previo | FC Schalke 04 vs. VfB Stuttgart: Neither team to score first? |
| $-95.66 | 97.6c | 0.0 | deportes_previo | Angers SCO vs. Racing Club de Lens: O/U 6.5 |
| $-91.92 | 95.0c | 0.0 | deportes_previo | Sudan vs. Senegal: O/U 5.5 |
| $-88.06 | 96.0c | 0.0 | deportes_previo | Spread: Pendikspor (-2.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $90.16 | 99.9c | 99.1c | otros_cierre |  | Will a 6.0+ magnitude earthquake occur in United States this month? |
| $91.03 | 93.0c | 78.5c | post_fin_90_97 |  | Will the highest temperature in Los Angeles be between 64-65°F on December 5? |
| $27.00 | 99.0c | 99.0c | deportes_previo |  | Spread: GKS Katowice (-3.5) |
| $91.20 | 95.0c | 95.0c | deportes_previo |  | Spread: GKS Katowice (-2.5) |
| $89.11 | 97.9c | 99.2c | deportes_previo |  | Spread: SD Aucas (-3.5) |
| $42.18 | 99.7c | 99.5c | clima_cierre |  | Stetson Hatters vs. Miami Hurricanes |
| $89.63 | 96.7c | 96.7c | deportes_previo |  | Texas State Bobcats vs. Houston Cougars |
| $78.48 | 99.0c | 62.6c | otros_cierre |  | Will Charles Leclerc finish fourth in the 2026 F1 Drivers' Championship? |
| $29.55 | 97.9c | 97.4c | clima_cierre |  | Maple Leafs vs. Hurricanes: O/U 2.5 |
| $66.29 | 99.7c | 98.5c | otros_cierre |  | Google Year in Search 2026 released by December 5? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 29981 | abiertas: 2752 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 7788 | 98.81c | 98.95% | +0.14 pts | -0.09 a +0.36 | 82 |
| clima_cierre | tocadas | 7279 | 98.83c | 98.87% | +0.04 pts | -0.20 a +0.28 | 82 |
| cripto_cierre | todas | 3658 | 98.52c | 97.76% | -0.76 pts | -1.24 a -0.29 | 82 |
| cripto_cierre | tocadas | 3321 | 98.59c | 97.53% | -1.06 pts | -1.58 a -0.53 | 82 |
| deportes_previo | todas | 13973 | 98.07c | 97.35% | -0.72 pts | -0.99 a -0.46 | 392 |
| deportes_previo | tocadas | 13611 | 98.11c | 97.34% | -0.77 pts | -1.04 a -0.51 | 384 |
| otros_cierre | todas | 4056 | 99.00c | 98.74% | -0.26 pts | -0.60 a +0.08 | 51 |
| otros_cierre | tocadas | 3542 | 98.93c | 98.56% | -0.37 pts | -0.76 a +0.02 | 51 |
| post_fin_90_97 | todas | 506 | 94.00c | 93.87% | -0.13 pts | -2.20 a +1.94 | 31 |
| post_fin_90_97 | tocadas | 432 | 94.07c | 92.82% | -1.25 pts | -3.66 a +1.17 | 31 |
| TOTAL | todas | 29981 | 98.38c | 97.94% | -0.43 pts | -0.59 a -0.27 | 638 |
| TOTAL | tocadas | 28185 | 98.39c | 97.84% | -0.55 pts | -0.72 a -0.39 | 630 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Latina Calcio (-3.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Denmark (-2.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-30.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Union San Felipe vs. Union Espanola: O/U 6.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | Will Drew Sample score the first touchdown?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will "Heartland" be the top global Netflix movie this week?
- 99.8c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Kuala Lumpur be 27°C on November 19?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $280 on November 19?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) finish week of November 16 above $270?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Amazon (AMZN) close at $245-$250 on the final day of trading of the week of Nov 16 – 

## Veredicto

Aun no hay veredicto: van 464 operaciones cerradas en 22.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
