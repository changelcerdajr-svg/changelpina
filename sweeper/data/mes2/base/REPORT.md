# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 4.9 de 28 | corridas: 104
- Capital inicial: $1,000.00 | valor actual: $988.52 | P&L: $-11.48 (-1.15%)
- Efectivo libre: $403.63 | en ordenes abiertas: $397.67 (8) | en posiciones: $200.28 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 132 colocadas, 6 llenadas, 18 tocadas sin llenarse (sorteo 30%), 100 expiradas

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
| $50.08 | 98.9c | 73.1c | otros_cierre |  | Will Meta (META) close above $710 on December 15? |
| $50.04 | 99.6c | 99.6c | otros_cierre |  | Will Tesla (TSLA) close above $330 on December 15? |
| $50.08 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $52,000 on December 15? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1873 | abiertas: 268 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 723 | 98.82c | 99.86% | +1.04 pts | +0.76 a +1.31 | 1 |
| cripto_cierre | tocadas | 551 | 98.68c | 99.82% | +1.14 pts | +0.78 a +1.50 | 1 |
| deportes_previo | todas | 949 | 98.16c | 98.74% | +0.58 pts | -0.13 a +1.29 | 12 |
| deportes_previo | tocadas | 812 | 98.09c | 98.65% | +0.55 pts | -0.24 a +1.35 | 11 |
| otros_cierre | todas | 197 | 98.87c | 100.00% | +1.13 pts | +1.04 a +1.21 | 0 |
| otros_cierre | tocadas | 123 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.42 | 0 |
| post_fin_95_97 | todas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| post_fin_95_97 | tocadas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| TOTAL | todas | 1873 | 98.49c | 99.31% | +0.82 pts | +0.44 a +1.20 | 13 |
| TOTAL | tocadas | 1490 | 98.35c | 99.19% | +0.84 pts | +0.39 a +1.30 | 12 |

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

Aun no hay veredicto: van 2 operaciones cerradas en 4.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
