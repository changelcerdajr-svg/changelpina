# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 8.0 de 28 | corridas: 188
- Capital inicial: $1,000.00 | valor actual: $1,022.54 | P&L: $+22.54 (+2.25%)
- Efectivo libre: $409.74 | en ordenes abiertas: $561.71 (11) | en posiciones: $51.10 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 271 colocadas, 33 llenadas, 92 tocadas sin llenarse (sorteo 30%), 135 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 10 | 98.97c | 100.00% | 72.2-100.0% | +1.03 pts | $+5.27 | 0.23 |
| deportes_previo | 8 | 97.82c | 100.00% | 67.6-100.0% | +2.18 pts | $+9.00 | 0.26 |
| otros_cierre | 13 | 99.07c | 100.00% | 77.2-100.0% | +0.93 pts | $+6.18 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 32 | 98.63c | 100.00% | 89.3-100.0% | +1.37 pts | $+22.54 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.10 | 99.1c | 99.1c | cripto_cierre |  | Will Bitcoin reach $50,000 on December 18? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3008 | abiertas: 510 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1134 | 98.78c | 99.91% | +1.13 pts | +0.95 a +1.31 | 1 |
| cripto_cierre | tocadas | 852 | 98.66c | 99.88% | +1.22 pts | +0.99 a +1.46 | 1 |
| deportes_previo | todas | 1472 | 98.14c | 98.57% | +0.44 pts | -0.17 a +1.04 | 21 |
| deportes_previo | tocadas | 1255 | 98.06c | 98.41% | +0.34 pts | -0.35 a +1.03 | 20 |
| otros_cierre | todas | 394 | 98.86c | 100.00% | +1.14 pts | +1.08 a +1.19 | 0 |
| otros_cierre | tocadas | 270 | 98.68c | 100.00% | +1.32 pts | +1.25 a +1.38 | 0 |
| post_fin_95_97 | todas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| post_fin_95_97 | tocadas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| TOTAL | todas | 3008 | 98.47c | 99.27% | +0.80 pts | +0.50 a +1.10 | 22 |
| TOTAL | tocadas | 2385 | 98.34c | 99.12% | +0.78 pts | +0.40 a +1.15 | 21 |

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

Aun no hay veredicto: van 32 operaciones cerradas en 8.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
