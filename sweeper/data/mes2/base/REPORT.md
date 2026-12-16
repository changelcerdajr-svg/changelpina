# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 5.7 de 28 | corridas: 125
- Capital inicial: $1,000.00 | valor actual: $1,003.88 | P&L: $+3.88 (+0.39%)
- Efectivo libre: $403.02 | en ordenes abiertas: $351.30 (7) | en posiciones: $250.56 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 171 colocadas, 15 llenadas, 40 tocadas sin llenarse (sorteo 30%), 109 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.06c | 100.00% | 56.6-100.0% | +0.94 pts | $+2.39 | 0.27 |
| deportes_previo | 2 | 98.65c | 100.00% | 34.2-100.0% | +1.35 pts | $+1.38 | 0.21 |
| otros_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.07 |
| TOTAL | 10 | 99.04c | 100.00% | 72.2-100.0% | +0.96 pts | $+4.88 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.19 | 96.0c | 96.0c | post_fin_95_97 |  | Will the Trump and Xi handshake last 2–6 seconds at the G20? |
| $50.19 | 97.7c | 96.2c | deportes_previo |  | Al Fayha Saudi Club vs. Al Nassr Saudi Club: O/U 7.5 |
| $50.17 | 98.2c | 98.2c | deportes_previo |  | HSV Hoek vs. AZ: O/U 0.5 |
| $50.19 | 98.4c | 98.4c | otros_cierre |  | Will Amazon (AMZN) close above $265 on December 16? |
| $49.83 | 98.4c | 98.1c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2116 | abiertas: 317 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 845 | 98.82c | 99.88% | +1.06 pts | +0.83 a +1.30 | 1 |
| cripto_cierre | tocadas | 629 | 98.66c | 99.84% | +1.18 pts | +0.86 a +1.50 | 1 |
| deportes_previo | todas | 1018 | 98.16c | 98.72% | +0.56 pts | -0.13 a +1.25 | 13 |
| deportes_previo | tocadas | 867 | 98.09c | 98.62% | +0.52 pts | -0.25 a +1.30 | 12 |
| otros_cierre | todas | 247 | 98.93c | 100.00% | +1.07 pts | +0.99 a +1.15 | 0 |
| otros_cierre | tocadas | 148 | 98.72c | 100.00% | +1.28 pts | +1.18 a +1.38 | 0 |
| post_fin_95_97 | todas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| post_fin_95_97 | tocadas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| TOTAL | todas | 2116 | 98.51c | 99.34% | +0.83 pts | +0.49 a +1.18 | 14 |
| TOTAL | tocadas | 1650 | 98.36c | 99.21% | +0.86 pts | +0.43 a +1.28 | 13 |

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

Aun no hay veredicto: van 10 operaciones cerradas en 5.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
