# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 6.7 de 28 | corridas: 150
- Capital inicial: $1,000.00 | valor actual: $1,015.50 | P&L: $+15.50 (+1.55%)
- Efectivo libre: $407.14 | en ordenes abiertas: $506.93 (10) | en posiciones: $101.38 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 211 colocadas, 23 llenadas, 59 tocadas sin llenarse (sorteo 30%), 119 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 7 | 98.89c | 100.00% | 64.6-100.0% | +1.11 pts | $+3.98 | 0.23 |
| deportes_previo | 6 | 97.93c | 100.00% | 61.0-100.0% | +2.07 pts | $+6.39 | 0.20 |
| otros_cierre | 7 | 99.16c | 100.00% | 64.6-100.0% | +0.84 pts | $+2.99 | 0.19 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 21 | 98.57c | 100.00% | 84.5-100.0% | +1.43 pts | $+15.45 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.68 | 99.7c | 99.8c | otros_cierre |  | Will the US national average gas price be less than $3.3600 on December 17? |
| $50.70 | 98.5c | 98.5c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2378 | abiertas: 388 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 912 | 98.79c | 99.89% | +1.10 pts | +0.88 a +1.32 | 1 |
| cripto_cierre | tocadas | 673 | 98.65c | 99.85% | +1.20 pts | +0.91 a +1.50 | 1 |
| deportes_previo | todas | 1196 | 98.14c | 98.83% | +0.69 pts | +0.08 a +1.29 | 14 |
| deportes_previo | tocadas | 1016 | 98.07c | 98.72% | +0.66 pts | -0.04 a +1.35 | 13 |
| otros_cierre | todas | 263 | 98.93c | 100.00% | +1.07 pts | +0.99 a +1.14 | 0 |
| otros_cierre | tocadas | 160 | 98.72c | 100.00% | +1.28 pts | +1.19 a +1.37 | 0 |
| post_fin_95_97 | todas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| post_fin_95_97 | tocadas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| TOTAL | todas | 2378 | 98.47c | 99.37% | +0.90 pts | +0.58 a +1.22 | 15 |
| TOTAL | tocadas | 1856 | 98.32c | 99.25% | +0.92 pts | +0.53 a +1.32 | 14 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.7c -> pago 0.0 | deportes_previo | tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.6c -> pago 0.0 | deportes_previo | tocada | Spread: Bulls (-28.5)
- 97.4c -> pago 0.0 | deportes_previo | tocada | Spread: Wellington Phoenix FC (-2.5)

## Veredicto

Aun no hay veredicto: van 21 operaciones cerradas en 6.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
