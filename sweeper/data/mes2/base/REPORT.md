# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 6.9 de 28 | corridas: 155
- Capital inicial: $1,000.00 | valor actual: $1,015.76 | P&L: $+15.76 (+1.58%)
- Efectivo libre: $406.95 | en ordenes abiertas: $405.73 (8) | en posiciones: $202.92 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 214 colocadas, 26 llenadas, 59 tocadas sin llenarse (sorteo 30%), 121 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 7 | 98.89c | 100.00% | 64.6-100.0% | +1.11 pts | $+3.98 | 0.23 |
| deportes_previo | 6 | 97.93c | 100.00% | 61.0-100.0% | +2.07 pts | $+6.39 | 0.20 |
| otros_cierre | 8 | 99.23c | 100.00% | 67.6-100.0% | +0.77 pts | $+3.14 | 0.20 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 22 | 98.62c | 100.00% | 85.1-100.0% | +1.38 pts | $+15.60 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.70 | 98.5c | 97.9c | otros_cierre |  | Will Apple (AAPL) close above $335 on December 17? |
| $50.70 | 98.6c | 99.5c | otros_cierre |  | Will Microsoft (MSFT) close above $400 on December 17? |
| $50.76 | 98.5c | 98.5c | otros_cierre |  | Will Tesla (TSLA) close above $390 on December 17? |
| $50.76 | 98.1c | 98.1c | cripto_cierre |  | Meta (META) Up or Down on December 17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2464 | abiertas: 408 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 987 | 98.79c | 99.90% | +1.10 pts | +0.90 a +1.31 | 1 |
| cripto_cierre | tocadas | 731 | 98.66c | 99.86% | +1.20 pts | +0.93 a +1.48 | 1 |
| deportes_previo | todas | 1203 | 98.14c | 98.84% | +0.69 pts | +0.09 a +1.30 | 14 |
| deportes_previo | tocadas | 1023 | 98.06c | 98.73% | +0.67 pts | -0.02 a +1.35 | 13 |
| otros_cierre | todas | 267 | 98.92c | 100.00% | +1.08 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 163 | 98.70c | 100.00% | +1.30 pts | +1.20 a +1.39 | 0 |
| post_fin_95_97 | todas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| post_fin_95_97 | tocadas | 7 | 95.96c | 100.00% | +4.04 pts | +3.57 a +4.51 | 0 |
| TOTAL | todas | 2464 | 98.48c | 99.39% | +0.91 pts | +0.60 a +1.22 | 15 |
| TOTAL | tocadas | 1924 | 98.34c | 99.27% | +0.94 pts | +0.56 a +1.32 | 14 |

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

Aun no hay veredicto: van 22 operaciones cerradas en 6.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
