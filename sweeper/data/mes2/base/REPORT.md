# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 8.9 de 28 | corridas: 211
- Capital inicial: $1,000.00 | valor actual: $1,025.42 | P&L: $+25.42 (+2.54%)
- Efectivo libre: $410.26 | en ordenes abiertas: $563.91 (11) | en posiciones: $51.27 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 304 colocadas, 38 llenadas, 107 tocadas sin llenarse (sorteo 30%), 148 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 13 | 98.99c | 100.00% | 77.2-100.0% | +1.01 pts | $+6.72 | 0.20 |
| deportes_previo | 10 | 97.98c | 100.00% | 72.2-100.0% | +2.02 pts | $+10.45 | 0.28 |
| otros_cierre | 13 | 99.07c | 100.00% | 77.2-100.0% | +0.93 pts | $+6.18 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 37 | 98.67c | 100.00% | 90.6-100.0% | +1.33 pts | $+25.45 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.27 | 97.4c | 97.4c | deportes_previo |  | St. Louis Blues vs. Washington Capitals: O/U 2.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3600 | abiertas: 356 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1270 | 98.78c | 99.84% | +1.07 pts | +0.85 a +1.29 | 2 |
| cripto_cierre | tocadas | 950 | 98.65c | 99.79% | +1.13 pts | +0.84 a +1.43 | 2 |
| deportes_previo | todas | 1881 | 98.18c | 98.88% | +0.71 pts | +0.23 a +1.18 | 21 |
| deportes_previo | tocadas | 1565 | 98.08c | 98.72% | +0.64 pts | +0.09 a +1.20 | 20 |
| otros_cierre | todas | 439 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 300 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 10 | 96.14c | 100.00% | +3.86 pts | +3.46 a +4.26 | 0 |
| post_fin_95_97 | tocadas | 10 | 96.14c | 100.00% | +3.86 pts | +3.46 a +4.26 | 0 |
| TOTAL | todas | 3600 | 98.47c | 99.36% | +0.90 pts | +0.64 a +1.16 | 23 |
| TOTAL | tocadas | 2825 | 98.33c | 99.22% | +0.89 pts | +0.57 a +1.22 | 22 |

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

Aun no hay veredicto: van 37 operaciones cerradas en 8.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
