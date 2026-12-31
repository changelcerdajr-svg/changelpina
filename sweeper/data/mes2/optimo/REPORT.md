# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 20.2 de 28 | corridas: 522
- Dias efectivos (con datos para ver llenados): 15.5 de 20.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 178 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 130 corridas
- Capital inicial: $1,000.00 | valor actual: $971.35 | P&L: $-28.65 (-2.86%)
- Efectivo libre: $200.66 | en ordenes abiertas: $482.88 (13) | en posiciones: $288.53 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 808 colocadas, 136 llenadas, 302 tocadas sin llenarse (sorteo 30%), 357 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 29 | 98.93c | 96.42% | 82.8-99.4% | -2.51 pts | $-36.51 | 0.91 |
| cripto_cierre | 38 | 99.04c | 97.24% | 86.5-99.5% | -1.80 pts | $-33.99 | 0.19 |
| deportes_ganador | 37 | 98.17c | 100.00% | 90.6-100.0% | +1.83 pts | $+32.50 | 0.55 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 130 | 98.81c | 98.37% | 94.6-99.6% | -0.43 pts | $-27.93 | 0.55 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 99.9c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $50.32 | 98.7c | 99.5c | otros_cierre |  | Will the next Grok model (4.8+) be released on December 27, 2026? |
| $44.42 | 98.8c | 99.4c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $48.27 | 99.7c | 99.4c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 30? |
| $48.29 | 97.3c | 94.0c | clima_cierre |  | Will it snow in Cleveland on New Year's Eve 2026? |
| $46.90 | 98.3c | 98.9c | deportes_ganador |  | Louisville Cardinals vs. Boston College Eagles (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 9071 | sin dato: 0 | abiertas: 2018 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4625 | 51 | 99.02c | 99.29% | +0.26 pts | +0.02 a +0.50 | 33 |
| clima_cierre | tocadas | 2557 | 49 | 98.78c | 98.87% | +0.08 pts | -0.31 a +0.47 | 29 |
| cripto_cierre | todas | 3065 | 218 | 98.80c | 99.61% | +0.81 pts | +0.49 a +1.13 | 12 |
| cripto_cierre | tocadas | 2100 | 150 | 98.67c | 99.43% | +0.76 pts | +0.29 a +1.23 | 12 |
| deportes_ganador | todas | 435 | 157 | 98.41c | 99.54% | +1.13 pts | +0.49 a +1.76 | 2 |
| deportes_ganador | tocadas | 313 | 137 | 98.28c | 99.68% | +1.40 pts | +0.77 a +2.04 | 1 |
| otros_cierre | todas | 946 | 72 | 98.87c | 100.00% | +1.13 pts | +1.01 a +1.25 | 0 |
| otros_cierre | tocadas | 652 | 66 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.41 | 0 |
| TOTAL | todas | 9071 | 498 | 98.90c | 99.48% | +0.58 pts | +0.39 a +0.76 | 47 |
| TOTAL | tocadas | 5622 | 402 | 98.70c | 99.25% | +0.55 pts | +0.28 a +0.82 | 42 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.3c -> pago 0.0 | clima_cierre | Will the highest temperature in Madrid be 18°C or higher on December 29?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 17°C on December 29?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 52°F and 53°F on December 25?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
