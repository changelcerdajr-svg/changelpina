# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 11.7 de 28 | corridas: 287
- Capital inicial: $1,000.00 | valor actual: $1,044.46 | P&L: $+44.46 (+4.45%)
- Efectivo libre: $314.43 | en ordenes abiertas: $417.34 (8) | en posiciones: $312.74 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 430 colocadas, 64 llenadas, 179 tocadas sin llenarse (sorteo 30%), 179 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 21 | 98.92c | 100.00% | 84.5-100.0% | +1.08 pts | $+11.77 | 0.21 |
| deportes_previo | 20 | 97.93c | 100.00% | 83.9-100.0% | +2.07 pts | $+21.58 | 0.28 |
| otros_cierre | 15 | 99.10c | 100.00% | 79.6-100.0% | +0.90 pts | $+6.91 | 0.24 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 58 | 98.52c | 100.00% | 93.8-100.0% | +1.48 pts | $+44.51 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.23 | 96.9c | 96.9c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $51.95 | 98.3c | 98.3c | deportes_previo |  | Spread: Asyut Petroleum SC (-2.5) |
| $52.16 | 99.2c | 99.2c | cripto_cierre |  | Will the price of Bitcoin be between $40,000 and $42,000 on December 22? |
| $52.23 | 99.7c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be between $38,000 and $40,000 on December 22? |
| $52.23 | 98.9c | 98.9c | deportes_previo |  | SC Braga vs. Académico de Viseu FC: O/U 7.5 |
| $51.95 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4601 | abiertas: 327 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1624 | 98.75c | 99.82% | +1.06 pts | +0.85 a +1.27 | 3 |
| cripto_cierre | tocadas | 1206 | 98.64c | 99.75% | +1.11 pts | +0.83 a +1.40 | 3 |
| deportes_previo | todas | 2426 | 98.13c | 98.74% | +0.62 pts | +0.18 a +1.05 | 32 |
| deportes_previo | tocadas | 2039 | 98.03c | 98.55% | +0.52 pts | +0.01 a +1.03 | 31 |
| otros_cierre | todas | 525 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 349 | 98.66c | 100.00% | +1.34 pts | +1.28 a +1.40 | 0 |
| post_fin_95_97 | todas | 26 | 96.21c | 100.00% | +3.79 pts | +3.57 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 21 | 96.20c | 100.00% | +3.80 pts | +3.57 a +4.04 | 0 |
| TOTAL | todas | 4601 | 98.42c | 99.27% | +0.85 pts | +0.61 a +1.10 | 35 |
| TOTAL | tocadas | 3615 | 98.28c | 99.10% | +0.82 pts | +0.51 a +1.12 | 34 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | tocada | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)

## Veredicto

Aun no hay veredicto: van 58 operaciones cerradas en 11.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
