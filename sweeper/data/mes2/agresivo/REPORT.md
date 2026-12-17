# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 6.1 de 28 | corridas: 134
- Capital inicial: $1,000.00 | valor actual: $933.98 | P&L: $-66.02 (-6.60%)
- Efectivo libre: $2.84 | en ordenes abiertas: $520.07 (6) | en posiciones: $419.64 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 170 colocadas, 44 llenadas, 45 tocadas sin llenarse (sorteo 30%), 75 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 11 | 98.92c | 90.75% | 62.3-98.4% | -8.16 pts | $-95.42 | 0.05 |
| deportes_previo | 15 | 97.35c | 100.00% | 79.6-100.0% | +2.65 pts | $+36.08 | 0.15 |
| otros_cierre | 12 | 99.80c | 100.00% | 75.7-100.0% | +0.20 pts | $+1.68 | 0.17 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 39 | 98.51c | 96.85% | 86.8-99.5% | -1.66 pts | $-57.46 | 0.12 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $6.39 | 92.0c | 26.0c | post_fin_90_97 |  | Will the highest temperature in Miami be between 72-73°F on December 16? |
| $103.92 | 97.3c | 94.3c | deportes_previo |  | Sacred Heart Pioneers vs. Georgetown Hoyas |
| $104.16 | 99.2c | 98.9c | deportes_previo |  | Texas Southern Tigers vs. Minnesota Golden Gophers |
| $103.92 | 99.8c | 99.7c | otros_cierre |  | Next Claude Opus (5.6+) released by December 16, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6961 | abiertas: 2273 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1818 | 98.85c | 98.84% | -0.01 pts | -0.49 a +0.48 | 21 |
| clima_cierre | tocadas | 1720 | 98.89c | 98.78% | -0.11 pts | -0.62 a +0.40 | 21 |
| cripto_cierre | todas | 1115 | 98.68c | 99.46% | +0.78 pts | +0.35 a +1.21 | 6 |
| cripto_cierre | tocadas | 1026 | 98.76c | 99.42% | +0.66 pts | +0.19 a +1.12 | 6 |
| deportes_previo | todas | 3331 | 97.93c | 96.88% | -1.05 pts | -1.64 a -0.46 | 104 |
| deportes_previo | tocadas | 3265 | 97.96c | 96.88% | -1.08 pts | -1.68 a -0.49 | 102 |
| otros_cierre | todas | 674 | 99.22c | 99.55% | +0.33 pts | -0.17 a +0.83 | 3 |
| otros_cierre | tocadas | 645 | 99.22c | 99.53% | +0.31 pts | -0.21 a +0.84 | 3 |
| post_fin_90_97 | todas | 23 | 94.20c | 95.65% | +1.45 pts | -7.17 a +10.07 | 1 |
| post_fin_90_97 | tocadas | 21 | 94.22c | 95.24% | +1.02 pts | -8.42 a +10.45 | 1 |
| TOTAL | todas | 6961 | 98.40c | 98.06% | -0.34 pts | -0.66 a -0.02 | 135 |
| TOTAL | tocadas | 6677 | 98.43c | 98.01% | -0.42 pts | -0.76 a -0.09 | 133 |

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

Aun no hay veredicto: van 39 operaciones cerradas en 6.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
