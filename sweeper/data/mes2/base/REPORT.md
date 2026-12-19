# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 8.3 de 28 | corridas: 195
- Capital inicial: $1,000.00 | valor actual: $1,022.93 | P&L: $+22.93 (+2.29%)
- Efectivo libre: $409.34 | en ordenes abiertas: $511.38 (10) | en posiciones: $102.29 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 282 colocadas, 35 llenadas, 96 tocadas sin llenarse (sorteo 30%), 141 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 11 | 98.98c | 100.00% | 74.1-100.0% | +1.02 pts | $+5.74 | 0.23 |
| deportes_previo | 8 | 97.82c | 100.00% | 67.6-100.0% | +2.18 pts | $+9.00 | 0.26 |
| otros_cierre | 13 | 99.07c | 100.00% | 77.2-100.0% | +0.93 pts | $+6.18 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 33 | 98.65c | 100.00% | 89.6-100.0% | +1.35 pts | $+23.01 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.14 | 98.4c | 98.4c | deportes_previo |  | Spread: NK Rudeš (-3.5) |
| $51.15 | 98.8c | 98.7c | deportes_previo |  | Spread: Newcastle United FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3165 | abiertas: 525 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1192 | 98.77c | 99.83% | +1.06 pts | +0.83 a +1.30 | 2 |
| cripto_cierre | tocadas | 899 | 98.65c | 99.78% | +1.13 pts | +0.82 a +1.44 | 2 |
| deportes_previo | todas | 1534 | 98.13c | 98.63% | +0.50 pts | -0.08 a +1.09 | 21 |
| deportes_previo | tocadas | 1303 | 98.05c | 98.47% | +0.42 pts | -0.25 a +1.08 | 20 |
| otros_cierre | todas | 431 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 299 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| post_fin_95_97 | tocadas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| TOTAL | todas | 3165 | 98.46c | 99.27% | +0.81 pts | +0.51 a +1.11 | 23 |
| TOTAL | tocadas | 2509 | 98.33c | 99.12% | +0.79 pts | +0.43 a +1.15 | 22 |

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

Aun no hay veredicto: van 33 operaciones cerradas en 8.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
