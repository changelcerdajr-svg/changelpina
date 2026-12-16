# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 5.2 de 28 | corridas: 112
- Capital inicial: $1,000.00 | valor actual: $1,003.38 | P&L: $+3.38 (+0.34%)
- Efectivo libre: $404.16 | en ordenes abiertas: $498.87 (10) | en posiciones: $100.22 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 145 colocadas, 8 llenadas, 24 tocadas sin llenarse (sorteo 30%), 103 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 2 | 98.25c | 100.00% | 34.2-100.0% | +1.75 pts | $+1.79 | 0.08 |
| deportes_previo | 1 | 99.30c | 100.00% | 20.7-100.0% | +0.70 pts | $+0.35 | 0.29 |
| otros_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.07 |
| TOTAL | 6 | 98.93c | 100.00% | 61.0-100.0% | +1.07 pts | $+3.25 | 0.11 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.08 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $52,000 on December 15? |
| $50.14 | 99.4c | 99.7c | cripto_cierre |  | Will Bitcoin reach $49,000 on December 15? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1949 | abiertas: 296 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 731 | 98.83c | 99.86% | +1.04 pts | +0.76 a +1.31 | 1 |
| cripto_cierre | tocadas | 553 | 98.68c | 99.82% | +1.14 pts | +0.78 a +1.50 | 1 |
| deportes_previo | todas | 997 | 98.17c | 98.70% | +0.53 pts | -0.17 a +1.23 | 13 |
| deportes_previo | tocadas | 847 | 98.09c | 98.58% | +0.49 pts | -0.31 a +1.28 | 12 |
| otros_cierre | todas | 217 | 98.88c | 100.00% | +1.12 pts | +1.04 a +1.20 | 0 |
| otros_cierre | tocadas | 138 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.41 | 0 |
| post_fin_95_97 | todas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| post_fin_95_97 | tocadas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| TOTAL | todas | 1949 | 98.49c | 99.28% | +0.79 pts | +0.42 a +1.17 | 14 |
| TOTAL | tocadas | 1542 | 98.35c | 99.16% | +0.81 pts | +0.35 a +1.26 | 13 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.7c -> pago 0.0 | deportes_previo | tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.4c -> pago 0.0 | deportes_previo | tocada | Spread: Wellington Phoenix FC (-2.5)
- 97.2c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 6.5

## Veredicto

Aun no hay veredicto: van 6 operaciones cerradas en 5.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
