# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 6.6 de 28 | corridas: 148
- Capital inicial: $1,000.00 | valor actual: $1,013.71 | P&L: $+13.71 (+1.37%)
- Efectivo libre: $355.48 | en ordenes abiertas: $455.82 (9) | en posiciones: $202.33 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 205 colocadas, 22 llenadas, 56 tocadas sin llenarse (sorteo 30%), 118 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 7 | 98.89c | 100.00% | 64.6-100.0% | +1.11 pts | $+3.98 | 0.23 |
| deportes_previo | 5 | 98.12c | 100.00% | 56.6-100.0% | +1.88 pts | $+4.82 | 0.22 |
| otros_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.74 | 0.19 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 18 | 98.52c | 100.00% | 82.4-100.0% | +1.48 pts | $+13.63 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.7c | 100.0c | otros_cierre |  | Will the ECB announce a 25 bps increase at the December 2026 meeting? |
| $50.68 | 99.8c | 99.6c | otros_cierre |  | Will the ECB announce no change at the December 2026 meeting? |
| $50.64 | 97.0c | 97.0c | deportes_previo |  | Spread: East Bengal FC (-2.5) |
| $50.68 | 99.7c | 99.8c | otros_cierre |  | Will the US national average gas price be less than $3.3600 on December 17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2364 | abiertas: 339 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 908 | 98.79c | 99.89% | +1.10 pts | +0.88 a +1.32 | 1 |
| cripto_cierre | tocadas | 671 | 98.65c | 99.85% | +1.21 pts | +0.91 a +1.50 | 1 |
| deportes_previo | todas | 1188 | 98.15c | 98.82% | +0.68 pts | +0.06 a +1.29 | 14 |
| deportes_previo | tocadas | 1008 | 98.07c | 98.71% | +0.64 pts | -0.05 a +1.34 | 13 |
| otros_cierre | todas | 261 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 160 | 98.72c | 100.00% | +1.28 pts | +1.19 a +1.37 | 0 |
| post_fin_95_97 | todas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| post_fin_95_97 | tocadas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| TOTAL | todas | 2364 | 98.47c | 99.37% | +0.89 pts | +0.57 a +1.21 | 15 |
| TOTAL | tocadas | 1846 | 98.32c | 99.24% | +0.92 pts | +0.52 a +1.31 | 14 |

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

Aun no hay veredicto: van 18 operaciones cerradas en 6.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
