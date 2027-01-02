# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.8 de 28 | corridas: 186
- Dias efectivos (con datos para ver llenados): 6.8 de 6.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 327 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 186 corridas
- Capital inicial: $1,000.00 | valor actual: $990.65 | P&L: $-9.35 (-0.94%)
- Efectivo libre: $447.14 | en ordenes abiertas: $493.96 (11) | en posiciones: $49.62 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 209 colocadas, 40 llenadas, 2 que solo se habrian llenado en la lectura optimista, 158 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.38c | 100.00% | 56.6-100.0% | +0.62 pts | $+1.56 | 0.16 |
| deportes_previo | 24 | 97.95c | 100.00% | 86.2-100.0% | +2.05 pts | $+24.22 | 0.25 |
| post_fin_95_97 | 9 | 96.19c | 88.70% | 56.5-98.0% | -7.49 pts | $-35.06 | 0.56 |
| TOTAL | 38 | 97.71c | 97.23% | 86.5-99.5% | -0.48 pts | $-9.28 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $5.15 | 97.7c | 97.2c | deportes_previo |  | Sydney FC vs. Brisbane Roar FC: O/U 6.5 |
| $44.46 | 97.6c | 97.5c | deportes_previo |  | Cagliari Calcio vs. Genoa CFC: O/U 5.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 5140 | sin dato: 0 | abiertas: 849 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1623 | 544 | 99.11c | 99.26% | +0.15 pts | -0.31 a +0.61 | 12 |
| cripto_cierre | optimista | 308 | 123 | 98.63c | 96.10% | -2.52 pts | -4.97 a -0.07 | 12 |
| cripto_cierre | conservadora | 267 | 116 | 98.53c | 95.51% | -3.02 pts | -5.85 a -0.20 | 12 |
| deportes_previo | todas | 1515 | 514 | 98.19c | 98.28% | +0.09 pts | -0.76 a +0.95 | 27 |
| deportes_previo | optimista | 67 | 59 | 98.14c | 98.51% | +0.37 pts | -2.56 a +3.30 | 1 |
| deportes_previo | conservadora | 63 | 57 | 98.08c | 98.41% | +0.33 pts | -2.78 a +3.45 | 1 |
| otros_cierre | todas | 1946 | 717 | 99.07c | 99.64% | +0.57 pts | +0.27 a +0.86 | 7 |
| otros_cierre | optimista | 119 | 84 | 98.90c | 94.96% | -3.95 pts | -8.32 a +0.43 | 6 |
| otros_cierre | conservadora | 96 | 69 | 98.72c | 93.75% | -4.97 pts | -10.34 a +0.39 | 6 |
| post_fin_95_97 | todas | 56 | 39 | 95.94c | 98.21% | +2.27 pts | -1.23 a +5.77 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 5140 | 1810 | 98.79c | 99.10% | +0.31 pts | -0.00 a +0.63 | 47 |
| TOTAL | optimista | 509 | 279 | 98.55c | 96.07% | -2.48 pts | -4.37 a -0.60 | 20 |
| TOTAL | conservadora | 440 | 254 | 98.43c | 95.45% | -2.98 pts | -5.15 a -0.80 | 20 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.9c -> pago 0.0 | otros_cierre | Will Netflix Game Controller be #1 Free App in the US Apple App Store on January 1?
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $50 and $60 on December 31?
- 98.5c -> pago 0.0 | otros_cierre | Will Grok 5 be released by December 31, 2026?
- 98.4c -> pago 0.0 | cripto_cierre | Will the price of Solana be above $60 on December 31?
- 98.3c -> pago 0.0 | deportes_previo | Middlesbrough FC vs. Preston North End FC: O/U 7.5
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.1c -> pago 0.0 | otros_cierre | Will the 5-year Treasury yield hit 5.00% before 2027?

## Veredicto

El periodo sigue abierto (6.8 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.48 pts (IC95 -4.37 a -0.60; n=509, 279 eventos, 20 perdidas)
- Conservadora: -2.98 pts (IC95 -5.15 a -0.80; n=440, 254 eventos, 20 perdidas)
