# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 5.6 de 28 | corridas: 122
- Capital inicial: $1,000.00 | valor actual: $1,001.87 | P&L: $+1.87 (+0.19%)
- Efectivo libre: $402.23 | en ordenes abiertas: $400.73 (8) | en posiciones: $200.74 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 166 colocadas, 12 llenadas, 38 tocadas sin llenarse (sorteo 30%), 108 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 98.90c | 100.00% | 51.0-100.0% | +1.10 pts | $+2.24 | 0.22 |
| deportes_previo | 1 | 99.30c | 100.00% | 20.7-100.0% | +0.70 pts | $+0.35 | 0.29 |
| otros_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.07 |
| TOTAL | 8 | 99.09c | 100.00% | 67.6-100.0% | +0.91 pts | $+3.70 | 0.17 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.19 | 96.0c | 92.2c | post_fin_95_97 |  | Will the Trump and Xi handshake last 2–6 seconds at the G20? |
| $50.19 | 98.0c | 97.8c | deportes_previo |  | Spread: SC Delhi (-3.5) |
| $50.19 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be between $50,000 and $52,000 on December 16? |
| $50.19 | 98.4c | 99.0c | otros_cierre |  | Will Amazon (AMZN) close above $265 on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2040 | abiertas: 320 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 781 | 98.82c | 99.87% | +1.05 pts | +0.80 a +1.31 | 1 |
| cripto_cierre | tocadas | 589 | 98.67c | 99.83% | +1.16 pts | +0.82 a +1.50 | 1 |
| deportes_previo | todas | 1009 | 98.16c | 98.71% | +0.55 pts | -0.15 a +1.24 | 13 |
| deportes_previo | tocadas | 858 | 98.09c | 98.60% | +0.51 pts | -0.28 a +1.29 | 12 |
| otros_cierre | todas | 246 | 98.93c | 100.00% | +1.07 pts | +0.99 a +1.15 | 0 |
| otros_cierre | tocadas | 148 | 98.72c | 100.00% | +1.28 pts | +1.18 a +1.38 | 0 |
| post_fin_95_97 | todas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| post_fin_95_97 | tocadas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| TOTAL | todas | 2040 | 98.50c | 99.31% | +0.81 pts | +0.45 a +1.17 | 14 |
| TOTAL | tocadas | 1599 | 98.36c | 99.19% | +0.83 pts | +0.39 a +1.27 | 13 |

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

Aun no hay veredicto: van 8 operaciones cerradas en 5.6 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
