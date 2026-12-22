# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 11.3 de 28 | corridas: 278
- Capital inicial: $1,000.00 | valor actual: $990.04 | P&L: $-9.96 (-1.00%)
- Efectivo libre: $200.06 | en ordenes abiertas: $741.30 (15) | en posiciones: $49.28 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 435 colocadas, 64 llenadas, 129 tocadas sin llenarse (sorteo 30%), 227 expiradas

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
| $49.28 | 99.2c | 98.0c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 22? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4826 | abiertas: 413 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2261 | 99.00c | 99.03% | +0.03 pts | -0.37 a +0.43 | 22 |
| clima_cierre | tocadas | 1176 | 98.73c | 98.21% | -0.52 pts | -1.27 a +0.24 | 21 |
| cripto_cierre | todas | 1752 | 98.79c | 99.89% | +1.10 pts | +0.93 a +1.26 | 2 |
| cripto_cierre | tocadas | 1269 | 98.68c | 99.84% | +1.16 pts | +0.94 a +1.39 | 2 |
| deportes_ganador | todas | 306 | 98.42c | 99.35% | +0.93 pts | +0.02 a +1.83 | 2 |
| deportes_ganador | tocadas | 217 | 98.26c | 99.54% | +1.28 pts | +0.37 a +2.19 | 1 |
| otros_cierre | todas | 507 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 339 | 98.66c | 100.00% | +1.34 pts | +1.28 a +1.40 | 0 |
| TOTAL | todas | 4826 | 98.87c | 99.46% | +0.59 pts | +0.38 a +0.80 | 26 |
| TOTAL | tocadas | 3001 | 98.67c | 99.20% | +0.53 pts | +0.21 a +0.85 | 24 |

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

Aun no hay veredicto: van 63 operaciones cerradas en 11.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
