# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 9.3 de 28 | corridas: 223
- Capital inicial: $1,000.00 | valor actual: $1,026.97 | P&L: $+26.97 (+2.70%)
- Efectivo libre: $412.14 | en ordenes abiertas: $614.83 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 321 colocadas, 39 llenadas, 119 tocadas sin llenarse (sorteo 30%), 151 expiradas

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

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3756 | abiertas: 447 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1315 | 98.77c | 99.85% | +1.08 pts | +0.87 a +1.29 | 2 |
| cripto_cierre | tocadas | 984 | 98.65c | 99.80% | +1.14 pts | +0.86 a +1.43 | 2 |
| deportes_previo | todas | 1991 | 98.17c | 98.90% | +0.72 pts | +0.26 a +1.18 | 22 |
| deportes_previo | tocadas | 1663 | 98.07c | 98.74% | +0.66 pts | +0.13 a +1.20 | 21 |
| otros_cierre | todas | 440 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.21 | 0 |
| otros_cierre | tocadas | 300 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 10 | 96.14c | 100.00% | +3.86 pts | +3.46 a +4.26 | 0 |
| post_fin_95_97 | tocadas | 10 | 96.14c | 100.00% | +3.86 pts | +3.46 a +4.26 | 0 |
| TOTAL | todas | 3756 | 98.45c | 99.36% | +0.91 pts | +0.65 a +1.16 | 24 |
| TOTAL | tocadas | 2957 | 98.32c | 99.22% | +0.90 pts | +0.58 a +1.22 | 23 |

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

Aun no hay veredicto: van 39 operaciones cerradas en 9.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
