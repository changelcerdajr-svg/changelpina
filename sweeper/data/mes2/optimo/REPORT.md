# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 21.0 de 28 | corridas: 544
- Dias efectivos (con datos para ver llenados): 16.4 de 21.0
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 227 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 152 corridas
- Capital inicial: $1,000.00 | valor actual: $972.82 | P&L: $-27.18 (-2.72%)
- Efectivo libre: $196.69 | en ordenes abiertas: $443.55 (11) | en posiciones: $333.85 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 836 colocadas, 143 llenadas, 313 tocadas sin llenarse (sorteo 30%), 369 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 30 | 98.96c | 96.54% | 83.3-99.4% | -2.42 pts | $-36.32 | 0.90 |
| cripto_cierre | 40 | 99.06c | 97.32% | 87.1-99.6% | -1.74 pts | $-33.83 | 0.19 |
| deportes_ganador | 40 | 98.18c | 100.00% | 91.2-100.0% | +1.82 pts | $+34.16 | 0.56 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 136 | 98.81c | 98.43% | 94.8-99.6% | -0.39 pts | $-25.91 | 0.54 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 99.8c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $50.32 | 98.7c | 99.5c | otros_cierre |  | Will the next Grok model (4.8+) be released on December 27, 2026? |
| $44.42 | 98.8c | 98.9c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $48.29 | 97.3c | 93.0c | clima_cierre |  | Will it snow in Cleveland on New Year's Eve 2026? |
| $48.56 | 99.0c | 98.5c | clima_cierre |  | Will a hurricane make landfall in Hawaii before 2027? |
| $43.18 | 98.8c | 100.0c | deportes_ganador |  | Montana State Bobcats vs. Portland State Vikings (W) |
| $48.75 | 98.8c | 99.1c | deportes_ganador |  | Michigan Wolverines vs. Purdue Boilermakers (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 9699 | sin dato: 0 | abiertas: 2756 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4863 | 53 | 99.03c | 99.30% | +0.28 pts | +0.04 a +0.51 | 34 |
| clima_cierre | tocadas | 2707 | 51 | 98.79c | 98.89% | +0.10 pts | -0.28 a +0.48 | 30 |
| cripto_cierre | todas | 3219 | 230 | 98.81c | 99.53% | +0.73 pts | +0.38 a +1.08 | 15 |
| cripto_cierre | tocadas | 2186 | 157 | 98.68c | 99.31% | +0.64 pts | +0.12 a +1.16 | 15 |
| deportes_ganador | todas | 446 | 163 | 98.41c | 99.55% | +1.14 pts | +0.52 a +1.76 | 2 |
| deportes_ganador | tocadas | 322 | 143 | 98.28c | 99.69% | +1.41 pts | +0.79 a +2.03 | 1 |
| otros_cierre | todas | 1171 | 80 | 98.87c | 100.00% | +1.13 pts | +1.02 a +1.23 | 0 |
| otros_cierre | tocadas | 788 | 75 | 98.69c | 100.00% | +1.31 pts | +1.22 a +1.40 | 0 |
| TOTAL | todas | 9699 | 526 | 98.91c | 99.47% | +0.57 pts | +0.39 a +0.75 | 51 |
| TOTAL | tocadas | 6003 | 426 | 98.71c | 99.23% | +0.53 pts | +0.26 a +0.79 | 46 |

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
