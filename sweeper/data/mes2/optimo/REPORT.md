# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 17.7 de 28 | corridas: 455
- Dias efectivos (con datos para ver llenados): 13.1 de 17.7
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 69 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 63 corridas
- Capital inicial: $1,000.00 | valor actual: $946.56 | P&L: $-53.44 (-5.34%)
- Efectivo libre: $203.46 | en ordenes abiertas: $365.39 (9) | en posiciones: $389.34 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 704 colocadas, 112 llenadas, 266 tocadas sin llenarse (sorteo 30%), 317 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 21 | 98.83c | 95.11% | 77.3-99.2% | -3.72 pts | $-39.54 | 0.85 |
| cripto_cierre | 31 | 99.05c | 96.73% | 83.8-99.4% | -2.32 pts | $-36.88 | 0.20 |
| deportes_ganador | 27 | 98.16c | 100.00% | 87.5-100.0% | +1.84 pts | $+25.30 | 0.48 |
| otros_cierre | 25 | 99.23c | 100.00% | 86.7-100.0% | +0.77 pts | $+9.31 | 0.68 |
| TOTAL | 104 | 98.81c | 98.02% | 93.3-99.5% | -0.79 pts | $-41.82 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 97.8c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $50.32 | 98.7c | 99.5c | otros_cierre |  | Will the next Grok model (4.8+) be released on December 27, 2026? |
| $50.36 | 99.6c | 99.6c | clima_cierre |  | Will the highest temperature in London be 9°C on December 28? |
| $50.36 | 99.4c | 99.5c | clima_cierre |  | Will the highest temperature in London be 10°C on December 28? |
| $40.42 | 98.2c | 70.0c | clima_cierre |  | Will the highest temperature in Paris be 11°C on December 28? |
| $50.32 | 98.7c | 99.5c | deportes_ganador |  | St. Thomas (FL) Bobcats vs. Florida Atlantic Owls |
| $50.32 | 99.0c | 99.3c | deportes_ganador |  | Fort Lauderdale Eagles vs. Jacksonville Dolphins |
| $46.90 | 99.3c | 99.2c | clima_cierre |  | Will the highest temperature in London be 10°C on December 29? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7876 | sin dato: 0 | abiertas: 639 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3994 | 46 | 99.02c | 99.27% | +0.25 pts | -0.01 a +0.52 | 29 |
| clima_cierre | tocadas | 2195 | 43 | 98.78c | 98.77% | -0.01 pts | -0.45 a +0.44 | 27 |
| cripto_cierre | todas | 2726 | 187 | 98.81c | 99.60% | +0.79 pts | +0.44 a +1.14 | 11 |
| cripto_cierre | tocadas | 1908 | 132 | 98.68c | 99.42% | +0.74 pts | +0.24 a +1.25 | 11 |
| deportes_ganador | todas | 357 | 134 | 98.41c | 99.44% | +1.03 pts | +0.26 a +1.81 | 2 |
| deportes_ganador | tocadas | 257 | 116 | 98.25c | 99.61% | +1.36 pts | +0.58 a +2.13 | 1 |
| otros_cierre | todas | 799 | 62 | 98.90c | 100.00% | +1.10 pts | +0.96 a +1.23 | 0 |
| otros_cierre | tocadas | 537 | 57 | 98.72c | 100.00% | +1.28 pts | +1.17 a +1.39 | 0 |
| TOTAL | todas | 7876 | 429 | 98.91c | 99.47% | +0.56 pts | +0.36 a +0.76 | 42 |
| TOTAL | tocadas | 4897 | 348 | 98.71c | 99.20% | +0.50 pts | +0.20 a +0.80 | 39 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 52°F and 53°F on December 25?
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 19°C on December 14?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
