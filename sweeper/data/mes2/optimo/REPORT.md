# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 11.7 de 28 | corridas: 288
- Capital inicial: $1,000.00 | valor actual: $990.91 | P&L: $-9.09 (-0.91%)
- Efectivo libre: $198.44 | en ordenes abiertas: $594.37 (12) | en posiciones: $197.83 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 457 colocadas, 67 llenadas, 143 tocadas sin llenarse (sorteo 30%), 235 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 10 | 98.43c | 89.58% | 59.6-98.2% | -8.84 pts | $-44.05 | 0.84 |
| cripto_cierre | 17 | 99.02c | 100.00% | 81.6-100.0% | +0.98 pts | $+8.38 | 0.22 |
| deportes_ganador | 22 | 98.10c | 100.00% | 85.1-100.0% | +1.90 pts | $+21.19 | 0.49 |
| otros_cierre | 14 | 99.22c | 100.00% | 78.5-100.0% | +0.78 pts | $+5.12 | 0.95 |
| TOTAL | 63 | 98.64c | 98.35% | 91.5-99.7% | -0.29 pts | $-9.36 | 0.58 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.28 | 99.2c | 99.8c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 22? |
| $49.52 | 99.6c | 99.2c | cripto_cierre |  | Will the price of Bitcoin be between $38,000 and $40,000 on December 22? |
| $49.54 | 99.8c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 22? |
| $49.50 | 99.4c | 99.7c | otros_cierre |  | Will "Dr. Seuss' The Grinch" be the top global Netflix movie this week? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4920 | abiertas: 608 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2332 | 99.00c | 99.06% | +0.05 pts | -0.34 a +0.45 | 22 |
| clima_cierre | tocadas | 1214 | 98.73c | 98.27% | -0.46 pts | -1.19 a +0.27 | 21 |
| cripto_cierre | todas | 1767 | 98.78c | 99.89% | +1.10 pts | +0.94 a +1.26 | 2 |
| cripto_cierre | tocadas | 1280 | 98.68c | 99.84% | +1.17 pts | +0.95 a +1.39 | 2 |
| deportes_ganador | todas | 306 | 98.42c | 99.35% | +0.93 pts | +0.02 a +1.83 | 2 |
| deportes_ganador | tocadas | 217 | 98.26c | 99.54% | +1.28 pts | +0.37 a +2.19 | 1 |
| otros_cierre | todas | 515 | 98.85c | 100.00% | +1.15 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 344 | 98.65c | 100.00% | +1.35 pts | +1.29 a +1.41 | 0 |
| TOTAL | todas | 4920 | 98.87c | 99.47% | +0.60 pts | +0.40 a +0.80 | 26 |
| TOTAL | tocadas | 3055 | 98.67c | 99.21% | +0.55 pts | +0.24 a +0.86 | 24 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?

## Veredicto

Aun no hay veredicto: van 63 operaciones cerradas en 11.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
