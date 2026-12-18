# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 7.2 de 28 | corridas: 164
- Capital inicial: $1,000.00 | valor actual: $1,018.85 | P&L: $+18.85 (+1.89%)
- Efectivo libre: $407.89 | en ordenes abiertas: $610.96 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 233 colocadas, 26 llenadas, 71 tocadas sin llenarse (sorteo 30%), 124 expiradas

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

- Resueltas: 2605 | abiertas: 331 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1011 | 98.78c | 99.90% | +1.12 pts | +0.92 a +1.32 | 1 |
| cripto_cierre | tocadas | 744 | 98.64c | 99.87% | +1.22 pts | +0.95 a +1.49 | 1 |
| deportes_previo | todas | 1300 | 98.14c | 98.77% | +0.63 pts | +0.03 a +1.23 | 16 |
| deportes_previo | tocadas | 1102 | 98.06c | 98.64% | +0.58 pts | -0.11 a +1.26 | 15 |
| otros_cierre | todas | 287 | 98.89c | 100.00% | +1.11 pts | +1.03 a +1.18 | 0 |
| otros_cierre | tocadas | 182 | 98.68c | 100.00% | +1.32 pts | +1.24 a +1.41 | 0 |
| post_fin_95_97 | todas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| post_fin_95_97 | tocadas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| TOTAL | todas | 2605 | 98.46c | 99.35% | +0.88 pts | +0.57 a +1.19 | 17 |
| TOTAL | tocadas | 2035 | 98.32c | 99.21% | +0.89 pts | +0.51 a +1.28 | 16 |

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

Aun no hay veredicto: van 26 operaciones cerradas en 7.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
