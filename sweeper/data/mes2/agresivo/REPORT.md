# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.6 de 28 | corridas: 148
- Capital inicial: $1,000.00 | valor actual: $943.56 | P&L: $-56.44 (-5.64%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $516.23 (7) | en posiciones: $427.73 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 197 colocadas, 55 llenadas, 54 tocadas sin llenarse (sorteo 30%), 81 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 12 | 98.92c | 91.23% | 64.6-98.5% | -7.69 pts | $-94.81 | 0.05 |
| deportes_previo | 21 | 97.61c | 100.00% | 84.5-100.0% | +2.39 pts | $+43.06 | 0.16 |
| otros_cierre | 13 | 99.80c | 100.00% | 77.2-100.0% | +0.20 pts | $+1.89 | 0.18 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 48 | 98.53c | 97.17% | 86.0-98.8% | -1.36 pts | $-56.04 | 0.14 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $85.52 | 99.7c | 99.6c | otros_cierre |  | Will the ECB announce no change at the December 2026 meeting? |
| $8.40 | 98.4c | 99.0c | deportes_previo |  | Spread: Al Riyadh Saudi Club (-2.5) |
| $21.69 | 99.8c | 99.8c | otros_cierre |  | Will the US national average gas price be less than $3.3600 on December 17? |
| $94.34 | 99.8c | 99.8c | otros_cierre |  | Will the US national average gas price be between $3.3600 and $3.3699 on Decembe |
| $94.34 | 97.3c | 97.3c | deportes_previo |  | Will Abha Saudi Club win on 2026-12-17? |
| $22.19 | 98.8c | 98.8c | deportes_previo |  | Al Hilal Saudi Club vs. Abha Saudi Club: O/U 0.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7540 | abiertas: 2476 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1968 | 98.86c | 98.78% | -0.08 pts | -0.56 a +0.40 | 24 |
| clima_cierre | tocadas | 1866 | 98.90c | 98.71% | -0.18 pts | -0.69 a +0.32 | 24 |
| cripto_cierre | todas | 1180 | 98.66c | 99.49% | +0.83 pts | +0.42 a +1.24 | 6 |
| cripto_cierre | tocadas | 1080 | 98.75c | 99.44% | +0.69 pts | +0.25 a +1.14 | 6 |
| deportes_previo | todas | 3672 | 97.92c | 97.00% | -0.92 pts | -1.47 a -0.37 | 110 |
| deportes_previo | tocadas | 3601 | 97.95c | 97.00% | -0.95 pts | -1.51 a -0.40 | 108 |
| otros_cierre | todas | 693 | 99.21c | 99.57% | +0.36 pts | -0.13 a +0.85 | 3 |
| otros_cierre | tocadas | 662 | 99.21c | 99.55% | +0.33 pts | -0.18 a +0.85 | 3 |
| post_fin_90_97 | todas | 27 | 94.28c | 96.30% | +2.01 pts | -5.33 a +9.36 | 1 |
| post_fin_90_97 | tocadas | 25 | 94.30c | 96.00% | +1.70 pts | -6.23 a +9.62 | 1 |
| TOTAL | todas | 7540 | 98.39c | 98.09% | -0.30 pts | -0.60 a +0.01 | 144 |
| TOTAL | tocadas | 7234 | 98.42c | 98.04% | -0.38 pts | -0.70 a -0.06 | 142 |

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

Aun no hay veredicto: van 48 operaciones cerradas en 6.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
