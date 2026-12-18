# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 7.1 de 28 | corridas: 161
- Capital inicial: $1,000.00 | valor actual: $1,018.85 | P&L: $+18.85 (+1.89%)
- Efectivo libre: $408.14 | en ordenes abiertas: $610.71 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 226 colocadas, 26 llenadas, 65 tocadas sin llenarse (sorteo 30%), 123 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 8 | 98.79c | 100.00% | 67.6-100.0% | +1.21 pts | $+4.97 | 0.21 |
| deportes_previo | 6 | 97.93c | 100.00% | 61.0-100.0% | +2.07 pts | $+6.39 | 0.20 |
| otros_cierre | 11 | 99.04c | 100.00% | 74.1-100.0% | +0.96 pts | $+5.41 | 0.19 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 26 | 98.59c | 100.00% | 87.1-100.0% | +1.41 pts | $+18.85 | 0.23 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2558 | abiertas: 347 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 996 | 98.79c | 99.90% | +1.11 pts | +0.90 a +1.31 | 1 |
| cripto_cierre | tocadas | 733 | 98.66c | 99.86% | +1.20 pts | +0.93 a +1.48 | 1 |
| deportes_previo | todas | 1287 | 98.14c | 98.76% | +0.62 pts | +0.01 a +1.22 | 16 |
| deportes_previo | tocadas | 1089 | 98.06c | 98.62% | +0.56 pts | -0.13 a +1.25 | 15 |
| otros_cierre | todas | 268 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 163 | 98.70c | 100.00% | +1.30 pts | +1.20 a +1.39 | 0 |
| post_fin_95_97 | todas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| post_fin_95_97 | tocadas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| TOTAL | todas | 2558 | 98.47c | 99.34% | +0.86 pts | +0.55 a +1.18 | 17 |
| TOTAL | tocadas | 1992 | 98.33c | 99.20% | +0.87 pts | +0.48 a +1.26 | 16 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.7c -> pago 0.0 | deportes_previo | tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.6c -> pago 0.0 | deportes_previo | tocada | Spread: Bulls (-28.5)

## Veredicto

Aun no hay veredicto: van 26 operaciones cerradas en 7.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
