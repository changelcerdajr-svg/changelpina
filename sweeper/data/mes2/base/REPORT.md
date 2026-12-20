# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 9.8 de 28 | corridas: 237
- Capital inicial: $1,000.00 | valor actual: $1,027.10 | P&L: $+27.10 (+2.71%)
- Efectivo libre: $411.58 | en ordenes abiertas: $461.35 (9) | en posiciones: $154.05 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 342 colocadas, 42 llenadas, 132 tocadas sin llenarse (sorteo 30%), 159 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 14 | 99.04c | 100.00% | 78.5-100.0% | +0.96 pts | $+6.88 | 0.20 |
| deportes_previo | 11 | 97.93c | 100.00% | 74.1-100.0% | +2.07 pts | $+11.82 | 0.28 |
| otros_cierre | 13 | 99.07c | 100.00% | 77.2-100.0% | +0.93 pts | $+6.18 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 39 | 98.66c | 100.00% | 91.0-100.0% | +1.34 pts | $+26.97 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.35 | 99.3c | 99.3c | deportes_previo |  | Spread: Elche CF (-3.5) |
| $51.35 | 99.1c | 99.1c | deportes_previo |  | Spread: Levante UD (-3.5) |
| $51.35 | 99.3c | 99.6c | deportes_previo |  | Portland State Vikings vs. Washington Huskies (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4005 | abiertas: 359 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1382 | 98.77c | 99.86% | +1.08 pts | +0.88 a +1.29 | 2 |
| cripto_cierre | tocadas | 1026 | 98.65c | 99.81% | +1.15 pts | +0.88 a +1.42 | 2 |
| deportes_previo | todas | 2160 | 98.15c | 98.89% | +0.74 pts | +0.30 a +1.18 | 24 |
| deportes_previo | tocadas | 1819 | 98.05c | 98.74% | +0.68 pts | +0.17 a +1.20 | 23 |
| otros_cierre | todas | 450 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 303 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.39 | 0 |
| post_fin_95_97 | todas | 13 | 96.22c | 100.00% | +3.78 pts | +3.47 a +4.10 | 0 |
| post_fin_95_97 | tocadas | 13 | 96.22c | 100.00% | +3.78 pts | +3.47 a +4.10 | 0 |
| TOTAL | todas | 4005 | 98.44c | 99.35% | +0.91 pts | +0.67 a +1.16 | 26 |
| TOTAL | tocadas | 3161 | 98.30c | 99.21% | +0.91 pts | +0.60 a +1.22 | 25 |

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

Aun no hay veredicto: van 39 operaciones cerradas en 9.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
