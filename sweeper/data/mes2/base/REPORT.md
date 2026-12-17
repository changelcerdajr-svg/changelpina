# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 6.4 de 28 | corridas: 141
- Capital inicial: $1,000.00 | valor actual: $1,012.95 | P&L: $+12.95 (+1.30%)
- Efectivo libre: $406.62 | en ordenes abiertas: $554.74 (11) | en posiciones: $50.19 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 196 colocadas, 18 llenadas, 54 tocadas sin llenarse (sorteo 30%), 113 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 7 | 98.89c | 100.00% | 64.6-100.0% | +1.11 pts | $+3.98 | 0.23 |
| deportes_previo | 5 | 98.12c | 100.00% | 56.6-100.0% | +1.88 pts | $+4.82 | 0.22 |
| otros_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.74 | 0.19 |
| TOTAL | 17 | 98.67c | 100.00% | 81.6-100.0% | +1.33 pts | $+11.54 | 0.22 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.19 | 96.0c | 98.7c | post_fin_95_97 |  | Will the Trump and Xi handshake last 2–6 seconds at the G20? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2352 | abiertas: 258 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 903 | 98.79c | 99.89% | +1.10 pts | +0.88 a +1.32 | 1 |
| cripto_cierre | tocadas | 671 | 98.65c | 99.85% | +1.21 pts | +0.91 a +1.50 | 1 |
| deportes_previo | todas | 1184 | 98.14c | 98.82% | +0.67 pts | +0.06 a +1.29 | 14 |
| deportes_previo | tocadas | 1006 | 98.07c | 98.71% | +0.64 pts | -0.06 a +1.34 | 13 |
| otros_cierre | todas | 259 | 98.92c | 100.00% | +1.08 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 159 | 98.71c | 100.00% | +1.29 pts | +1.19 a +1.38 | 0 |
| post_fin_95_97 | todas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| post_fin_95_97 | tocadas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| TOTAL | todas | 2352 | 98.47c | 99.36% | +0.89 pts | +0.57 a +1.21 | 15 |
| TOTAL | tocadas | 1842 | 98.33c | 99.24% | +0.91 pts | +0.52 a +1.31 | 14 |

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

Aun no hay veredicto: van 17 operaciones cerradas en 6.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
