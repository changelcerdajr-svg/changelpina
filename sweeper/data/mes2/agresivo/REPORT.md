# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.4 de 28 | corridas: 142
- Capital inicial: $1,000.00 | valor actual: $938.13 | P&L: $-61.87 (-6.19%)
- Efectivo libre: $1.85 | en ordenes abiertas: $614.81 (8) | en posiciones: $324.04 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 186 colocadas, 49 llenadas, 51 tocadas sin llenarse (sorteo 30%), 78 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 12 | 98.92c | 91.23% | 64.6-98.5% | -7.69 pts | $-94.81 | 0.05 |
| deportes_previo | 17 | 97.47c | 100.00% | 81.6-100.0% | +2.53 pts | $+39.81 | 0.15 |
| otros_cierre | 13 | 99.80c | 100.00% | 77.2-100.0% | +0.20 pts | $+1.89 | 0.18 |
| post_fin_90_97 | 2 | 94.43c | 49.53% | 9.5-90.5% | -44.89 pts | $-6.19 | 0.21 |
| TOTAL | 44 | 98.53c | 97.00% | 84.9-98.7% | -1.53 pts | $-59.30 | 0.13 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $34.80 | 98.8c | 98.2c | deportes_previo |  | Spread: Sumqayit FK (-1.5) |
| $59.24 | 99.8c | 96.8c | deportes_previo |  | Sabah Masazir vs. Sumqayit FK: O/U 7.5 |
| $93.96 | 97.8c | 97.8c | deportes_previo |  | Sabah Masazir vs. Sumqayit FK: O/U 0.5 |
| $34.80 | 98.3c | 97.7c | deportes_previo |  | Spread: Mumbai City FC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7419 | abiertas: 2109 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1961 | 98.86c | 98.78% | -0.08 pts | -0.56 a +0.40 | 24 |
| clima_cierre | tocadas | 1859 | 98.90c | 98.71% | -0.19 pts | -0.69 a +0.32 | 24 |
| cripto_cierre | todas | 1167 | 98.68c | 99.49% | +0.80 pts | +0.39 a +1.22 | 6 |
| cripto_cierre | tocadas | 1069 | 98.77c | 99.44% | +0.67 pts | +0.22 a +1.12 | 6 |
| deportes_previo | todas | 3584 | 97.92c | 97.01% | -0.91 pts | -1.46 a -0.35 | 107 |
| deportes_previo | tocadas | 3516 | 97.95c | 97.01% | -0.94 pts | -1.50 a -0.38 | 105 |
| otros_cierre | todas | 682 | 99.21c | 99.56% | +0.35 pts | -0.14 a +0.85 | 3 |
| otros_cierre | tocadas | 651 | 99.21c | 99.54% | +0.33 pts | -0.19 a +0.85 | 3 |
| post_fin_90_97 | todas | 25 | 94.22c | 96.00% | +1.78 pts | -6.16 a +9.71 | 1 |
| post_fin_90_97 | tocadas | 23 | 94.24c | 95.65% | +1.41 pts | -7.21 a +10.03 | 1 |
| TOTAL | todas | 7419 | 98.39c | 98.10% | -0.29 pts | -0.60 a +0.01 | 141 |
| TOTAL | tocadas | 7118 | 98.42c | 98.05% | -0.38 pts | -0.70 a -0.06 | 139 |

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

Aun no hay veredicto: van 44 operaciones cerradas en 6.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
