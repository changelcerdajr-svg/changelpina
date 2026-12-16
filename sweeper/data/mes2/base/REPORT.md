# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 5.9 de 28 | corridas: 129
- Capital inicial: $1,000.00 | valor actual: $1,006.59 | P&L: $+6.59 (+0.66%)
- Efectivo libre: $404.98 | en ordenes abiertas: $502.34 (10) | en posiciones: $100.36 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 179 colocadas, 15 llenadas, 43 tocadas sin llenarse (sorteo 30%), 111 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.06c | 100.00% | 56.6-100.0% | +0.94 pts | $+2.39 | 0.27 |
| deportes_previo | 3 | 98.33c | 100.00% | 43.8-100.0% | +1.67 pts | $+2.56 | 0.18 |
| otros_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.74 | 0.19 |
| TOTAL | 13 | 98.84c | 100.00% | 77.2-100.0% | +1.16 pts | $+7.69 | 0.22 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.19 | 96.0c | 92.2c | post_fin_95_97 |  | Will the Trump and Xi handshake last 2–6 seconds at the G20? |
| $50.17 | 98.2c | 100.0c | deportes_previo |  | HSV Hoek vs. AZ: O/U 0.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2156 | abiertas: 315 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 848 | 98.82c | 99.88% | +1.07 pts | +0.83 a +1.30 | 1 |
| cripto_cierre | tocadas | 629 | 98.66c | 99.84% | +1.18 pts | +0.86 a +1.50 | 1 |
| deportes_previo | todas | 1053 | 98.16c | 98.77% | +0.61 pts | -0.06 a +1.27 | 13 |
| deportes_previo | tocadas | 900 | 98.09c | 98.67% | +0.58 pts | -0.17 a +1.33 | 12 |
| otros_cierre | todas | 249 | 98.93c | 100.00% | +1.07 pts | +0.99 a +1.15 | 0 |
| otros_cierre | tocadas | 150 | 98.71c | 100.00% | +1.29 pts | +1.19 a +1.38 | 0 |
| post_fin_95_97 | todas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| post_fin_95_97 | tocadas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| TOTAL | todas | 2156 | 98.50c | 99.35% | +0.85 pts | +0.51 a +1.19 | 14 |
| TOTAL | tocadas | 1685 | 98.35c | 99.23% | +0.88 pts | +0.46 a +1.30 | 13 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.7c -> pago 0.0 | deportes_previo | tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.4c -> pago 0.0 | deportes_previo | tocada | Spread: Wellington Phoenix FC (-2.5)
- 97.2c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 6.5

## Veredicto

Aun no hay veredicto: van 13 operaciones cerradas en 5.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
