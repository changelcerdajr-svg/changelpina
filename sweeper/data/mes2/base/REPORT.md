# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.1 de 28 | corridas: 300
- Capital inicial: $1,000.00 | valor actual: $1,050.22 | P&L: $+50.22 (+5.02%)
- Efectivo libre: $370.50 | en ordenes abiertas: $366.91 (7) | en posiciones: $312.24 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 453 colocadas, 72 llenadas, 190 tocadas sin llenarse (sorteo 30%), 184 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 24 | 98.91c | 100.00% | 86.2-100.0% | +1.09 pts | $+13.53 | 0.20 |
| deportes_previo | 24 | 98.03c | 100.00% | 86.2-100.0% | +1.97 pts | $+24.76 | 0.26 |
| otros_cierre | 16 | 99.13c | 100.00% | 80.6-100.0% | +0.87 pts | $+7.11 | 0.23 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 66 | 98.56c | 100.00% | 94.5-100.0% | +1.44 pts | $+49.65 | 0.24 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.23 | 96.9c | 99.9c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $51.95 | 99.6c | 99.6c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |
| $52.01 | 99.4c | 96.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 22, 2026? |
| $51.90 | 99.4c | 100.0c | otros_cierre |  | Shipping targeted in Hormuz on December 22, 2026? |
| $52.45 | 97.3c | 97.2c | deportes_previo |  | Alabama State Hornets vs. Hawaii Rainbow Warriors |
| $51.71 | 99.5c | 99.8c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 22? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4744 | abiertas: 311 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1702 | 98.76c | 99.82% | +1.07 pts | +0.86 a +1.27 | 3 |
| cripto_cierre | tocadas | 1254 | 98.64c | 99.76% | +1.12 pts | +0.85 a +1.40 | 3 |
| deportes_previo | todas | 2485 | 98.13c | 98.77% | +0.64 pts | +0.22 a +1.07 | 32 |
| deportes_previo | tocadas | 2089 | 98.04c | 98.59% | +0.55 pts | +0.05 a +1.05 | 31 |
| otros_cierre | todas | 531 | 98.85c | 100.00% | +1.15 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 351 | 98.65c | 100.00% | +1.35 pts | +1.29 a +1.41 | 0 |
| post_fin_95_97 | todas | 26 | 96.21c | 100.00% | +3.79 pts | +3.57 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 21 | 96.20c | 100.00% | +3.80 pts | +3.57 a +4.04 | 0 |
| TOTAL | todas | 4744 | 98.42c | 99.29% | +0.87 pts | +0.63 a +1.10 | 35 |
| TOTAL | tocadas | 3715 | 98.29c | 99.13% | +0.84 pts | +0.54 a +1.13 | 34 |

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

Aun no hay veredicto: van 66 operaciones cerradas en 12.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
