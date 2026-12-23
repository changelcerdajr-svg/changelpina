# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 12.4 de 28 | corridas: 306
- Capital inicial: $1,000.00 | valor actual: $995.66 | P&L: $-4.34 (-0.43%)
- Efectivo libre: $350.01 | en ordenes abiertas: $546.02 (11) | en posiciones: $99.22 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 500 colocadas, 75 llenadas, 172 tocadas sin llenarse (sorteo 30%), 242 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 11 | 98.50c | 90.54% | 62.3-98.4% | -7.96 pts | $-43.65 | 0.85 |
| cripto_cierre | 23 | 99.05c | 100.00% | 85.7-100.0% | +0.95 pts | $+10.99 | 0.21 |
| deportes_ganador | 23 | 98.12c | 100.00% | 85.7-100.0% | +1.88 pts | $+21.94 | 0.47 |
| otros_cierre | 16 | 99.21c | 100.00% | 80.6-100.0% | +0.79 pts | $+5.97 | 0.87 |
| TOTAL | 73 | 98.70c | 98.58% | 92.6-99.8% | -0.13 pts | $-4.75 | 0.54 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.57 | 99.6c | 99.7c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |
| $49.65 | 98.5c | 99.2c | clima_cierre |  | Will the highest temperature in London be 14°C on December 23? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5274 | abiertas: 390 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2479 | 99.00c | 99.07% | +0.07 pts | -0.30 a +0.45 | 23 |
| clima_cierre | tocadas | 1294 | 98.73c | 98.30% | -0.43 pts | -1.13 a +0.27 | 22 |
| cripto_cierre | todas | 1907 | 98.78c | 99.69% | +0.91 pts | +0.65 a +1.16 | 6 |
| cripto_cierre | tocadas | 1373 | 98.66c | 99.56% | +0.90 pts | +0.55 a +1.25 | 6 |
| deportes_ganador | todas | 337 | 98.40c | 99.41% | +1.00 pts | +0.18 a +1.82 | 2 |
| deportes_ganador | tocadas | 245 | 98.26c | 99.59% | +1.33 pts | +0.52 a +2.14 | 1 |
| otros_cierre | todas | 551 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 366 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 5274 | 98.87c | 99.41% | +0.54 pts | +0.34 a +0.75 | 31 |
| TOTAL | tocadas | 3278 | 98.66c | 99.12% | +0.45 pts | +0.13 a +0.78 | 29 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?

## Veredicto

Aun no hay veredicto: van 73 operaciones cerradas en 12.4 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
