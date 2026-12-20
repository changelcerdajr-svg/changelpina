# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 9.7 de 28 | corridas: 234
- Capital inicial: $1,000.00 | valor actual: $1,026.97 | P&L: $+26.97 (+2.70%)
- Efectivo libre: $410.79 | en ordenes abiertas: $564.83 (11) | en posiciones: $51.35 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 338 colocadas, 40 llenadas, 131 tocadas sin llenarse (sorteo 30%), 156 expiradas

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
| $51.35 | 99.3c | 99.3c | deportes_previo |  | Portland State Vikings vs. Washington Huskies (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3875 | abiertas: 477 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1329 | 98.76c | 99.85% | +1.08 pts | +0.87 a +1.30 | 2 |
| cripto_cierre | tocadas | 991 | 98.65c | 99.80% | +1.15 pts | +0.87 a +1.43 | 2 |
| deportes_previo | todas | 2090 | 98.16c | 98.95% | +0.79 pts | +0.35 a +1.23 | 22 |
| deportes_previo | tocadas | 1751 | 98.06c | 98.80% | +0.74 pts | +0.23 a +1.25 | 21 |
| otros_cierre | todas | 443 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.21 | 0 |
| otros_cierre | tocadas | 302 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.39 | 0 |
| post_fin_95_97 | todas | 13 | 96.22c | 100.00% | +3.78 pts | +3.47 a +4.10 | 0 |
| post_fin_95_97 | tocadas | 13 | 96.22c | 100.00% | +3.78 pts | +3.47 a +4.10 | 0 |
| TOTAL | todas | 3875 | 98.44c | 99.38% | +0.94 pts | +0.69 a +1.19 | 24 |
| TOTAL | tocadas | 3057 | 98.31c | 99.25% | +0.94 pts | +0.64 a +1.25 | 23 |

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

Aun no hay veredicto: van 39 operaciones cerradas en 9.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
