# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.2 de 28 | corridas: 137
- Capital inicial: $1,000.00 | valor actual: $933.59 | P&L: $-66.41 (-6.64%)
- Efectivo libre: $-0.00 | en ordenes abiertas: $568.77 (8) | en posiciones: $376.66 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 175 colocadas, 45 llenadas, 45 tocadas sin llenarse (sorteo 30%), 77 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 11 | 98.92c | 90.75% | 62.3-98.4% | -8.16 pts | $-95.42 | 0.05 |
| deportes_previo | 16 | 97.34c | 100.00% | 80.6-100.0% | +2.66 pts | $+38.97 | 0.15 |
| otros_cierre | 12 | 99.80c | 100.00% | 75.7-100.0% | +0.20 pts | $+1.68 | 0.17 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 40 | 98.47c | 96.94% | 87.1-99.6% | -1.53 pts | $-54.58 | 0.12 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $6.39 | 92.0c | 0.1c | post_fin_90_97 |  | Will the highest temperature in Miami be between 72-73°F on December 16? |
| $104.16 | 99.2c | 94.5c | deportes_previo |  | Texas Southern Tigers vs. Minnesota Golden Gophers |
| $103.92 | 99.8c | 99.7c | otros_cierre |  | Next Claude Opus (5.6+) released by December 16, 2026? |
| $60.94 | 99.0c | 99.0c | cripto_cierre |  | Bitcoin Up or Down - December 16, 8:00PM-12:00AM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 7109 | abiertas: 2274 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1849 | 98.85c | 98.76% | -0.10 pts | -0.60 a +0.40 | 23 |
| clima_cierre | tocadas | 1750 | 98.89c | 98.69% | -0.21 pts | -0.73 a +0.32 | 23 |
| cripto_cierre | todas | 1128 | 98.67c | 99.47% | +0.79 pts | +0.37 a +1.22 | 6 |
| cripto_cierre | tocadas | 1031 | 98.76c | 99.42% | +0.66 pts | +0.20 a +1.13 | 6 |
| deportes_previo | todas | 3435 | 97.93c | 96.97% | -0.95 pts | -1.52 a -0.38 | 104 |
| deportes_previo | tocadas | 3369 | 97.96c | 96.97% | -0.98 pts | -1.56 a -0.41 | 102 |
| otros_cierre | todas | 674 | 99.22c | 99.55% | +0.33 pts | -0.17 a +0.83 | 3 |
| otros_cierre | tocadas | 645 | 99.22c | 99.53% | +0.31 pts | -0.21 a +0.84 | 3 |
| post_fin_90_97 | todas | 23 | 94.20c | 95.65% | +1.45 pts | -7.17 a +10.07 | 1 |
| post_fin_90_97 | tocadas | 21 | 94.22c | 95.24% | +1.02 pts | -8.42 a +10.45 | 1 |
| TOTAL | todas | 7109 | 98.40c | 98.07% | -0.32 pts | -0.64 a -0.01 | 137 |
| TOTAL | tocadas | 6816 | 98.43c | 98.02% | -0.41 pts | -0.73 a -0.08 | 135 |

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

Aun no hay veredicto: van 40 operaciones cerradas en 6.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
