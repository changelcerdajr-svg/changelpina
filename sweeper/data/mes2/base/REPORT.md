# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 6.2 de 28 | corridas: 137
- Capital inicial: $1,000.00 | valor actual: $1,009.67 | P&L: $+9.67 (+0.97%)
- Efectivo libre: $405.26 | en ordenes abiertas: $402.39 (8) | en posiciones: $200.96 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 192 colocadas, 18 llenadas, 54 tocadas sin llenarse (sorteo 30%), 112 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.06c | 100.00% | 56.6-100.0% | +0.94 pts | $+2.39 | 0.27 |
| deportes_previo | 4 | 98.30c | 100.00% | 51.0-100.0% | +1.70 pts | $+3.48 | 0.21 |
| otros_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.74 | 0.19 |
| TOTAL | 14 | 98.79c | 100.00% | 78.5-100.0% | +1.21 pts | $+8.61 | 0.22 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.19 | 96.0c | 98.1c | post_fin_95_97 |  | Will the Trump and Xi handshake last 2–6 seconds at the G20? |
| $50.20 | 99.4c | 99.6c | cripto_cierre |  | Will Ethereum reach $1,500 on December 16? |
| $50.23 | 97.5c | 98.6c | cripto_cierre |  | Will Ethereum reach $1,450 on December 16? |
| $50.34 | 97.4c | 96.1c | deportes_previo |  | Dota 2: Indonesia vs Venezuela (BO1) - IESF World Championship Group A |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2291 | abiertas: 261 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 859 | 98.81c | 99.88% | +1.08 pts | +0.84 a +1.31 | 1 |
| cripto_cierre | tocadas | 632 | 98.66c | 99.84% | +1.18 pts | +0.87 a +1.50 | 1 |
| deportes_previo | todas | 1170 | 98.15c | 98.80% | +0.66 pts | +0.03 a +1.28 | 14 |
| deportes_previo | tocadas | 994 | 98.07c | 98.69% | +0.62 pts | -0.08 a +1.33 | 13 |
| otros_cierre | todas | 256 | 98.92c | 100.00% | +1.08 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 157 | 98.72c | 100.00% | +1.28 pts | +1.19 a +1.38 | 0 |
| post_fin_95_97 | todas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| post_fin_95_97 | tocadas | 6 | 95.95c | 100.00% | +4.05 pts | +3.49 a +4.61 | 0 |
| TOTAL | todas | 2291 | 98.47c | 99.35% | +0.87 pts | +0.54 a +1.20 | 15 |
| TOTAL | tocadas | 1789 | 98.33c | 99.22% | +0.89 pts | +0.48 a +1.30 | 14 |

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

Aun no hay veredicto: van 14 operaciones cerradas en 6.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
