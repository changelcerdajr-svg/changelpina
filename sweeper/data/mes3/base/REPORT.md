# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.6 de 28 | corridas: 153
- Dias efectivos (con datos para ver llenados): 5.6 de 5.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 232 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 153 corridas
- Capital inicial: $1,000.00 | valor actual: $982.60 | P&L: $-17.40 (-1.74%)
- Efectivo libre: $321.46 | en ordenes abiertas: $514.13 (11) | en posiciones: $196.04 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 172 colocadas, 31 llenadas, 2 que solo se habrian llenado en la lectura optimista, 130 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 18 | 97.95c | 100.00% | 82.4-100.0% | +2.05 pts | $+19.16 | 0.26 |
| post_fin_95_97 | 6 | 96.33c | 100.00% | 61.0-100.0% | +3.67 pts | $+11.55 | 0.62 |
| TOTAL | 27 | 97.75c | 100.00% | 87.5-100.0% | +2.25 pts | $+31.62 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.48 | 95.3c | 99.7c | post_fin_95_97 |  | Will the highest temperature in Seattle be between 50°F and 51°F on December 31? |
| $51.48 | 96.9c | 0.1c | post_fin_95_97 |  | Will the highest temperature in New York City be between 48°F and 49°F on Decemb |
| $44.10 | 98.4c | 98.5c | deportes_previo |  | Spread: Adelaide United FC (-3.5) |
| $48.98 | 97.4c | 97.4c | deportes_previo |  | Spread: Auckland FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 2401 | sin dato: 0 | abiertas: 2669 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 847 | 261 | 98.94c | 98.70% | -0.24 pts | -1.10 a +0.61 | 11 |
| cripto_cierre | optimista | 207 | 84 | 98.54c | 94.69% | -3.86 pts | -7.39 a -0.32 | 11 |
| cripto_cierre | conservadora | 184 | 83 | 98.44c | 94.02% | -4.42 pts | -8.40 a -0.44 | 11 |
| deportes_previo | todas | 1085 | 402 | 98.05c | 97.97% | -0.08 pts | -1.19 a +1.03 | 22 |
| deportes_previo | optimista | 53 | 46 | 98.03c | 98.11% | +0.08 pts | -3.63 a +3.79 | 1 |
| deportes_previo | conservadora | 50 | 45 | 97.98c | 98.00% | +0.02 pts | -3.91 a +3.95 | 1 |
| otros_cierre | todas | 427 | 148 | 98.83c | 100.00% | +1.17 pts | +1.08 a +1.26 | 0 |
| otros_cierre | optimista | 30 | 20 | 98.70c | 100.00% | +1.30 pts | +0.99 a +1.61 | 0 |
| otros_cierre | conservadora | 27 | 17 | 98.61c | 100.00% | +1.39 pts | +1.07 a +1.70 | 0 |
| post_fin_95_97 | todas | 42 | 30 | 96.00c | 100.00% | +4.00 pts | +3.76 a +4.24 | 0 |
| post_fin_95_97 | optimista | 12 | 11 | 96.10c | 100.00% | +3.90 pts | +3.48 a +4.32 | 0 |
| post_fin_95_97 | conservadora | 11 | 10 | 96.15c | 100.00% | +3.85 pts | +3.41 a +4.28 | 0 |
| TOTAL | todas | 2401 | 838 | 98.47c | 98.63% | +0.16 pts | -0.43 a +0.74 | 33 |
| TOTAL | optimista | 302 | 160 | 98.37c | 96.03% | -2.35 pts | -4.84 a +0.15 | 12 |
| TOTAL | conservadora | 272 | 154 | 98.28c | 95.59% | -2.70 pts | -5.47 a +0.08 | 12 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $50 and $60 on December 31?
- 98.4c -> pago 0.0 | cripto_cierre | Will the price of Solana be above $60 on December 31?
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.9c -> pago 0.0 | deportes_previo | Central Coast Mariners FC vs. Melbourne City FC: O/U 6.5
- 97.9c -> pago 0.0 | cripto_cierre | Solana Up or Down on December 31?
- 97.9c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $60 and $70 on December 31?

## Veredicto

El periodo sigue abierto (5.6 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.35 pts (IC95 -4.84 a +0.15; n=302, 160 eventos, 12 perdidas)
- Conservadora: -2.70 pts (IC95 -5.47 a +0.08; n=272, 154 eventos, 12 perdidas)
