# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.2 de 28 | corridas: 168
- Dias efectivos (con datos para ver llenados): 6.2 de 6.2
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 261 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 168 corridas
- Capital inicial: $1,000.00 | valor actual: $986.87 | P&L: $-13.13 (-1.31%)
- Efectivo libre: $399.67 | en ordenes abiertas: $587.20 (13) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 190 colocadas, 35 llenadas, 2 que solo se habrian llenado en la lectura optimista, 142 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 99.35c | 100.00% | 51.0-100.0% | +0.65 pts | $+1.31 | 0.17 |
| deportes_previo | 23 | 97.98c | 100.00% | 85.7-100.0% | +2.02 pts | $+22.95 | 0.25 |
| post_fin_95_97 | 8 | 96.27c | 87.32% | 52.9-97.8% | -8.95 pts | $-37.39 | 0.61 |
| TOTAL | 35 | 97.74c | 97.00% | 85.5-99.5% | -0.74 pts | $-13.13 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4541 | sin dato: 0 | abiertas: 1092 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1447 | 488 | 99.12c | 99.24% | +0.12 pts | -0.39 a +0.63 | 11 |
| cripto_cierre | optimista | 268 | 107 | 98.66c | 95.90% | -2.77 pts | -5.52 a -0.01 | 11 |
| cripto_cierre | conservadora | 233 | 101 | 98.54c | 95.28% | -3.26 pts | -6.44 a -0.09 | 11 |
| deportes_previo | todas | 1301 | 481 | 98.17c | 98.23% | +0.05 pts | -0.89 a +0.99 | 24 |
| deportes_previo | optimista | 63 | 55 | 98.19c | 98.41% | +0.23 pts | -2.89 a +3.34 | 1 |
| deportes_previo | conservadora | 59 | 53 | 98.13c | 98.31% | +0.18 pts | -3.15 a +3.50 | 1 |
| otros_cierre | todas | 1738 | 682 | 99.05c | 99.65% | +0.60 pts | +0.29 a +0.92 | 6 |
| otros_cierre | optimista | 108 | 75 | 98.91c | 95.37% | -3.54 pts | -8.03 a +0.96 | 5 |
| otros_cierre | conservadora | 88 | 63 | 98.74c | 94.32% | -4.42 pts | -9.88 a +1.04 | 5 |
| post_fin_95_97 | todas | 55 | 38 | 95.96c | 98.18% | +2.22 pts | -1.34 a +5.78 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4541 | 1685 | 98.78c | 99.10% | +0.31 pts | -0.03 a +0.65 | 42 |
| TOTAL | optimista | 454 | 250 | 98.57c | 96.04% | -2.53 pts | -4.57 a -0.50 | 18 |
| TOTAL | conservadora | 394 | 229 | 98.44c | 95.43% | -3.01 pts | -5.35 a -0.66 | 18 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $50 and $60 on December 31?
- 98.5c -> pago 0.0 | otros_cierre | Will Grok 5 be released by December 31, 2026?
- 98.4c -> pago 0.0 | cripto_cierre | Will the price of Solana be above $60 on December 31?
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.1c -> pago 0.0 | otros_cierre | Will the 5-year Treasury yield hit 5.00% before 2027?
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.9c -> pago 0.0 | deportes_previo | Central Coast Mariners FC vs. Melbourne City FC: O/U 6.5

## Veredicto

El periodo sigue abierto (6.2 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.53 pts (IC95 -4.57 a -0.50; n=454, 250 eventos, 18 perdidas)
- Conservadora: -3.01 pts (IC95 -5.35 a -0.66; n=394, 229 eventos, 18 perdidas)
