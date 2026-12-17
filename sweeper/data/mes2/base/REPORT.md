# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 6.2 de 28 | corridas: 138
- Capital inicial: $1,000.00 | valor actual: $1,012.69 | P&L: $+12.69 (+1.27%)
- Efectivo libre: $405.57 | en ordenes abiertas: $504.10 (10) | en posiciones: $100.52 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 195 colocadas, 18 llenadas, 54 tocadas sin llenarse (sorteo 30%), 113 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 7 | 98.89c | 100.00% | 64.6-100.0% | +1.11 pts | $+3.98 | 0.23 |
| deportes_previo | 4 | 98.30c | 100.00% | 51.0-100.0% | +1.70 pts | $+3.48 | 0.21 |
| otros_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.74 | 0.19 |
| TOTAL | 16 | 98.75c | 100.00% | 80.6-100.0% | +1.25 pts | $+10.20 | 0.21 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.19 | 96.0c | 98.2c | post_fin_95_97 |  | Will the Trump and Xi handshake last 2–6 seconds at the G20? |
| $50.34 | 97.4c | 100.0c | deportes_previo |  | Dota 2: Indonesia vs Venezuela (BO1) - IESF World Championship Group A |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2337 | abiertas: 242 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 897 | 98.79c | 99.89% | +1.09 pts | +0.87 a +1.32 | 1 |
| cripto_cierre | tocadas | 666 | 98.65c | 99.85% | +1.20 pts | +0.90 a +1.50 | 1 |
| deportes_previo | todas | 1178 | 98.14c | 98.81% | +0.67 pts | +0.05 a +1.29 | 14 |
| deportes_previo | tocadas | 1000 | 98.07c | 98.70% | +0.63 pts | -0.07 a +1.34 | 13 |
| otros_cierre | todas | 256 | 98.92c | 100.00% | +1.08 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 157 | 98.72c | 100.00% | +1.28 pts | +1.19 a +1.38 | 0 |
| post_fin_95_97 | todas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| post_fin_95_97 | tocadas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| TOTAL | todas | 2337 | 98.47c | 99.36% | +0.88 pts | +0.56 a +1.21 | 15 |
| TOTAL | tocadas | 1829 | 98.33c | 99.23% | +0.91 pts | +0.51 a +1.31 | 14 |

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

Aun no hay veredicto: van 16 operaciones cerradas en 6.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
