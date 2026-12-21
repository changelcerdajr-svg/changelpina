# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 10.6 de 28 | corridas: 259
- Capital inicial: $1,000.00 | valor actual: $1,035.15 | P&L: $+35.15 (+3.51%)
- Efectivo libre: $416.64 | en ordenes abiertas: $566.51 (11) | en posiciones: $51.69 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 375 colocadas, 50 llenadas, 147 tocadas sin llenarse (sorteo 30%), 167 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 17 | 99.01c | 100.00% | 81.6-100.0% | +0.99 pts | $+8.70 | 0.21 |
| deportes_previo | 17 | 98.04c | 100.00% | 81.6-100.0% | +1.96 pts | $+17.29 | 0.29 |
| otros_cierre | 14 | 99.06c | 100.00% | 78.5-100.0% | +0.94 pts | $+6.75 | 0.22 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 49 | 98.62c | 100.00% | 92.7-100.0% | +1.38 pts | $+34.83 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.69 | 98.8c | 99.4c | cripto_cierre |  | Will the price of Bitcoin be between $40,000 and $42,000 on December 21? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4284 | abiertas: 280 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1488 | 98.77c | 99.87% | +1.10 pts | +0.91 a +1.29 | 2 |
| cripto_cierre | tocadas | 1104 | 98.65c | 99.82% | +1.17 pts | +0.92 a +1.43 | 2 |
| deportes_previo | todas | 2300 | 98.14c | 98.87% | +0.73 pts | +0.29 a +1.16 | 26 |
| deportes_previo | tocadas | 1927 | 98.05c | 98.70% | +0.65 pts | +0.15 a +1.16 | 25 |
| otros_cierre | todas | 472 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 318 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 24 | 96.27c | 100.00% | +3.73 pts | +3.52 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 20 | 96.20c | 100.00% | +3.80 pts | +3.55 a +4.04 | 0 |
| TOTAL | todas | 4284 | 98.43c | 99.35% | +0.92 pts | +0.68 a +1.16 | 28 |
| TOTAL | tocadas | 3369 | 98.29c | 99.20% | +0.91 pts | +0.60 a +1.21 | 27 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)

## Veredicto

Aun no hay veredicto: van 49 operaciones cerradas en 10.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
