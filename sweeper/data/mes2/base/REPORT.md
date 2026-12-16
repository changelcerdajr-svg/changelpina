# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 5.2 de 28 | corridas: 113
- Capital inicial: $1,000.00 | valor actual: $1,003.70 | P&L: $+3.70 (+0.37%)
- Efectivo libre: $404.42 | en ordenes abiertas: $599.29 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 150 colocadas, 8 llenadas, 27 tocadas sin llenarse (sorteo 30%), 103 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 98.90c | 100.00% | 51.0-100.0% | +1.10 pts | $+2.24 | 0.22 |
| deportes_previo | 1 | 99.30c | 100.00% | 20.7-100.0% | +0.70 pts | $+0.35 | 0.29 |
| otros_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.07 |
| TOTAL | 8 | 99.09c | 100.00% | 67.6-100.0% | +0.91 pts | $+3.70 | 0.17 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1998 | abiertas: 265 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 768 | 98.83c | 99.87% | +1.04 pts | +0.78 a +1.30 | 1 |
| cripto_cierre | tocadas | 579 | 98.69c | 99.83% | +1.14 pts | +0.80 a +1.48 | 1 |
| deportes_previo | todas | 1004 | 98.16c | 98.71% | +0.54 pts | -0.16 a +1.24 | 13 |
| deportes_previo | tocadas | 853 | 98.09c | 98.59% | +0.50 pts | -0.29 a +1.29 | 12 |
| otros_cierre | todas | 222 | 98.89c | 100.00% | +1.11 pts | +1.03 a +1.19 | 0 |
| otros_cierre | tocadas | 143 | 98.72c | 100.00% | +1.28 pts | +1.18 a +1.38 | 0 |
| post_fin_95_97 | todas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| post_fin_95_97 | tocadas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| TOTAL | todas | 1998 | 98.50c | 99.30% | +0.80 pts | +0.44 a +1.17 | 14 |
| TOTAL | tocadas | 1579 | 98.36c | 99.18% | +0.82 pts | +0.37 a +1.26 | 13 |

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

Aun no hay veredicto: van 8 operaciones cerradas en 5.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
