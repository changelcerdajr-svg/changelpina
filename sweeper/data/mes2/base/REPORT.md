# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 4.9 de 28 | corridas: 105
- Capital inicial: $1,000.00 | valor actual: $1,002.90 | P&L: $+2.90 (+0.29%)
- Efectivo libre: $404.61 | en ordenes abiertas: $498.20 (10) | en posiciones: $100.08 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 136 colocadas, 7 llenadas, 19 tocadas sin llenarse (sorteo 30%), 100 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 2 | 98.25c | 100.00% | 34.2-100.0% | +1.75 pts | $+1.79 | 0.08 |
| otros_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.07 |
| TOTAL | 5 | 98.86c | 100.00% | 56.6-100.0% | +1.14 pts | $+2.90 | 0.07 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 99.3c | 99.3c | deportes_previo |  | Campbell Fighting Camels vs. Duke Blue Devils |
| $50.08 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $52,000 on December 15? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1880 | abiertas: 267 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 723 | 98.82c | 99.86% | +1.04 pts | +0.76 a +1.31 | 1 |
| cripto_cierre | tocadas | 551 | 98.68c | 99.82% | +1.14 pts | +0.78 a +1.50 | 1 |
| deportes_previo | todas | 956 | 98.16c | 98.74% | +0.59 pts | -0.12 a +1.29 | 12 |
| deportes_previo | tocadas | 819 | 98.09c | 98.66% | +0.57 pts | -0.22 a +1.35 | 11 |
| otros_cierre | todas | 197 | 98.87c | 100.00% | +1.13 pts | +1.04 a +1.21 | 0 |
| otros_cierre | tocadas | 123 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.42 | 0 |
| post_fin_95_97 | todas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| post_fin_95_97 | tocadas | 4 | 95.80c | 100.00% | +4.20 pts | +3.42 a +4.98 | 0 |
| TOTAL | todas | 1880 | 98.48c | 99.31% | +0.83 pts | +0.45 a +1.20 | 13 |
| TOTAL | tocadas | 1497 | 98.35c | 99.20% | +0.85 pts | +0.40 a +1.30 | 12 |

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

Aun no hay veredicto: van 5 operaciones cerradas en 4.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
