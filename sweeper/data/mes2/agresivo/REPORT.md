# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.7 de 28 | corridas: 150
- Capital inicial: $1,000.00 | valor actual: $941.03 | P&L: $-58.97 (-5.90%)
- Efectivo libre: $0.00 | en ordenes abiertas: $507.66 (7) | en posiciones: $436.55 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 199 colocadas, 56 llenadas, 55 tocadas sin llenarse (sorteo 30%), 81 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 12 | 98.92c | 91.23% | 64.6-98.5% | -7.69 pts | $-94.81 | 0.05 |
| deportes_previo | 21 | 97.61c | 100.00% | 84.5-100.0% | +2.39 pts | $+43.06 | 0.16 |
| otros_cierre | 14 | 99.79c | 100.00% | 78.5-100.0% | +0.21 pts | $+2.15 | 0.18 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 49 | 98.55c | 97.23% | 86.3-98.9% | -1.32 pts | $-55.79 | 0.14 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $8.40 | 98.4c | 99.0c | deportes_previo |  | Spread: Al Riyadh Saudi Club (-2.5) |
| $21.69 | 99.8c | 99.8c | otros_cierre |  | Will the US national average gas price be less than $3.3600 on December 17? |
| $94.34 | 99.8c | 100.0c | otros_cierre |  | Will the US national average gas price be between $3.3600 and $3.3699 on Decembe |
| $94.34 | 97.3c | 96.0c | deportes_previo |  | Will Abha Saudi Club win on 2026-12-17? |
| $22.19 | 98.8c | 91.2c | deportes_previo |  | Al Hilal Saudi Club vs. Abha Saudi Club: O/U 0.5 |
| $94.34 | 95.0c | 95.0c | deportes_previo |  | Abha Saudi Club leading at halftime? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7676 | abiertas: 2524 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2079 | 98.87c | 98.75% | -0.12 pts | -0.59 a +0.35 | 26 |
| clima_cierre | tocadas | 1969 | 98.90c | 98.68% | -0.23 pts | -0.72 a +0.27 | 26 |
| cripto_cierre | todas | 1190 | 98.67c | 99.50% | +0.83 pts | +0.42 a +1.24 | 6 |
| cripto_cierre | tocadas | 1090 | 98.75c | 99.45% | +0.70 pts | +0.26 a +1.14 | 6 |
| deportes_previo | todas | 3681 | 97.92c | 97.01% | -0.91 pts | -1.46 a -0.36 | 110 |
| deportes_previo | tocadas | 3609 | 97.95c | 97.01% | -0.95 pts | -1.50 a -0.39 | 108 |
| otros_cierre | todas | 699 | 99.21c | 99.57% | +0.36 pts | -0.12 a +0.85 | 3 |
| otros_cierre | tocadas | 665 | 99.21c | 99.55% | +0.34 pts | -0.17 a +0.85 | 3 |
| post_fin_90_97 | todas | 27 | 94.28c | 96.30% | +2.01 pts | -5.33 a +9.36 | 1 |
| post_fin_90_97 | tocadas | 25 | 94.30c | 96.00% | +1.70 pts | -6.23 a +9.62 | 1 |
| TOTAL | todas | 7676 | 98.40c | 98.10% | -0.30 pts | -0.60 a +0.00 | 146 |
| TOTAL | tocadas | 7358 | 98.43c | 98.04% | -0.38 pts | -0.70 a -0.07 | 144 |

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

Aun no hay veredicto: van 49 operaciones cerradas en 6.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
