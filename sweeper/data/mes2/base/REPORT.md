# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 4.7 de 28 | corridas: 99
- Capital inicial: $1,000.00 | valor actual: $1,000.00 | P&L: $+0.00 (+0.00%)
- Efectivo libre: $400.00 | en ordenes abiertas: $500.00 (10) | en posiciones: $100.00 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 116 colocadas, 2 llenadas, 6 tocadas sin llenarse (sorteo 30%), 98 expiradas

## Operaciones cerradas: pago real contra precio pagado

Todavia no hay operaciones cerradas.

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 99.3c | 99.3c | otros_cierre |  | Next Claude Opus (5.6+) released by December 14, 2026? |
| $50.00 | 97.6c | 97.6c | cripto_cierre |  | Ethereum Up or Down - December 14, 8:00PM-12:00AM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1787 | abiertas: 230 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 660 | 98.81c | 99.85% | +1.04 pts | +0.74 a +1.35 | 1 |
| cripto_cierre | tocadas | 506 | 98.66c | 99.80% | +1.14 pts | +0.75 a +1.53 | 1 |
| deportes_previo | todas | 937 | 98.16c | 98.72% | +0.56 pts | -0.16 a +1.28 | 12 |
| deportes_previo | tocadas | 802 | 98.09c | 98.63% | +0.54 pts | -0.27 a +1.34 | 11 |
| otros_cierre | todas | 187 | 98.88c | 100.00% | +1.12 pts | +1.03 a +1.21 | 0 |
| otros_cierre | tocadas | 115 | 98.68c | 100.00% | +1.32 pts | +1.22 a +1.43 | 0 |
| post_fin_95_97 | todas | 3 | 96.07c | 100.00% | +3.93 pts | +3.11 a +4.75 | 0 |
| post_fin_95_97 | tocadas | 3 | 96.07c | 100.00% | +3.93 pts | +3.11 a +4.75 | 0 |
| TOTAL | todas | 1787 | 98.47c | 99.27% | +0.80 pts | +0.41 a +1.20 | 13 |
| TOTAL | tocadas | 1426 | 98.34c | 99.16% | +0.82 pts | +0.35 a +1.29 | 12 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.4c -> pago 0.0 | deportes_previo | tocada | Spread: Wellington Phoenix FC (-2.5)
- 97.2c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 6.5
- 97.2c -> pago 0.0 | deportes_previo | tocada | 1st Half Spread: Hull City AFC (-1.5)

## Veredicto

Aun no hay veredicto: van 0 operaciones cerradas en 4.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
