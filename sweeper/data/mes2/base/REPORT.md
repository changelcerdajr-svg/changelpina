# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 4.8 de 28 | corridas: 102
- Capital inicial: $1,000.00 | valor actual: $1,001.58 | P&L: $+1.58 (+0.16%)
- Efectivo libre: $401.03 | en ordenes abiertas: $500.40 (10) | en posiciones: $100.16 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 126 colocadas, 4 llenadas, 12 tocadas sin llenarse (sorteo 30%), 100 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 97.60c | 100.00% | 20.7-100.0% | +2.40 pts | $+1.23 | 0.04 |
| otros_cierre | 1 | 99.30c | 100.00% | 20.7-100.0% | +0.70 pts | $+0.35 | 0.04 |
| TOTAL | 2 | 98.45c | 100.00% | 34.2-100.0% | +1.55 pts | $+1.58 | 0.04 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.08 | 98.9c | 98.9c | cripto_cierre |  | EWY (EWY) Up or Down on December 15? |
| $50.08 | 98.9c | 98.9c | otros_cierre |  | Will Meta (META) close above $710 on December 15? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1858 | abiertas: 258 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 723 | 98.82c | 99.86% | +1.04 pts | +0.76 a +1.31 | 1 |
| cripto_cierre | tocadas | 551 | 98.68c | 99.82% | +1.14 pts | +0.78 a +1.50 | 1 |
| deportes_previo | todas | 941 | 98.15c | 98.72% | +0.57 pts | -0.15 a +1.29 | 12 |
| deportes_previo | tocadas | 806 | 98.09c | 98.64% | +0.54 pts | -0.26 a +1.35 | 11 |
| otros_cierre | todas | 191 | 98.90c | 100.00% | +1.10 pts | +1.01 a +1.19 | 0 |
| otros_cierre | tocadas | 119 | 98.72c | 100.00% | +1.28 pts | +1.18 a +1.39 | 0 |
| post_fin_95_97 | todas | 3 | 96.07c | 100.00% | +3.93 pts | +3.11 a +4.75 | 0 |
| post_fin_95_97 | tocadas | 3 | 96.07c | 100.00% | +3.93 pts | +3.11 a +4.75 | 0 |
| TOTAL | todas | 1858 | 98.49c | 99.30% | +0.81 pts | +0.43 a +1.19 | 13 |
| TOTAL | tocadas | 1479 | 98.36c | 99.19% | +0.83 pts | +0.38 a +1.29 | 12 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.4c -> pago 0.0 | deportes_previo | tocada | Spread: Wellington Phoenix FC (-2.5)
- 97.2c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 6.5
- 97.2c -> pago 0.0 | deportes_previo | tocada | 1st Half Spread: Hull City AFC (-1.5)

## Veredicto

Aun no hay veredicto: van 2 operaciones cerradas en 4.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
