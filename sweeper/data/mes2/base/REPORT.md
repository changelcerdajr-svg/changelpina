# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 11.4 de 28 | corridas: 279
- Capital inicial: $1,000.00 | valor actual: $1,041.82 | P&L: $+41.82 (+4.18%)
- Efectivo libre: $416.12 | en ordenes abiertas: $416.38 (8) | en posiciones: $207.69 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 413 colocadas, 59 llenadas, 168 tocadas sin llenarse (sorteo 30%), 178 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 20 | 99.00c | 100.00% | 83.9-100.0% | +1.00 pts | $+10.27 | 0.21 |
| deportes_previo | 18 | 98.00c | 100.00% | 82.4-100.0% | +2.00 pts | $+18.76 | 0.29 |
| otros_cierre | 15 | 99.10c | 100.00% | 79.6-100.0% | +0.90 pts | $+6.91 | 0.24 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 55 | 98.59c | 100.00% | 93.5-100.0% | +1.41 pts | $+40.19 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.89 | 97.0c | 100.0c | deportes_previo |  | Java United FC vs. PSS Sleman: O/U 0.5 |
| $51.90 | 97.7c | 97.7c | deportes_previo |  | Spread: PSS Sleman (-2.5) |
| $51.95 | 97.2c | 97.2c | cripto_cierre |  | Bitcoin Up or Down - December 22, 12:00AM-4:00AM ET |
| $51.95 | 99.6c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4572 | abiertas: 278 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1612 | 98.76c | 99.81% | +1.05 pts | +0.84 a +1.27 | 3 |
| cripto_cierre | tocadas | 1196 | 98.64c | 99.75% | +1.11 pts | +0.82 a +1.39 | 3 |
| deportes_previo | todas | 2416 | 98.13c | 98.74% | +0.61 pts | +0.17 a +1.05 | 32 |
| deportes_previo | tocadas | 2032 | 98.03c | 98.55% | +0.51 pts | +0.00 a +1.03 | 31 |
| otros_cierre | todas | 519 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 344 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 25 | 96.26c | 100.00% | +3.74 pts | +3.54 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 21 | 96.20c | 100.00% | +3.80 pts | +3.57 a +4.04 | 0 |
| TOTAL | todas | 4572 | 98.42c | 99.27% | +0.84 pts | +0.60 a +1.09 | 35 |
| TOTAL | tocadas | 3593 | 98.29c | 99.10% | +0.81 pts | +0.50 a +1.11 | 34 |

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

Aun no hay veredicto: van 55 operaciones cerradas en 11.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
