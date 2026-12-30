# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 19.8 de 28 | corridas: 511
- Dias efectivos (con datos para ver llenados): 15.2 de 19.8
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 163 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 119 corridas
- Capital inicial: $1,000.00 | valor actual: $964.48 | P&L: $-35.52 (-3.55%)
- Efectivo libre: $195.29 | en ordenes abiertas: $283.19 (8) | en posiciones: $488.08 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 791 colocadas, 133 llenadas, 297 tocadas sin llenarse (sorteo 30%), 353 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 26 | 98.89c | 96.01% | 81.1-99.3% | -2.88 pts | $-37.53 | 0.89 |
| cripto_cierre | 37 | 99.06c | 97.16% | 86.2-99.5% | -1.89 pts | $-34.68 | 0.19 |
| deportes_ganador | 33 | 98.23c | 100.00% | 89.6-100.0% | +1.77 pts | $+28.68 | 0.53 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 122 | 98.83c | 98.28% | 94.2-99.5% | -0.55 pts | $-33.45 | 0.53 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 94.5c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $50.32 | 98.7c | 99.5c | otros_cierre |  | Will the next Grok model (4.8+) be released on December 27, 2026? |
| $48.08 | 99.3c | 98.7c | clima_cierre |  | Will the highest temperature in London be 10°C on December 30? |
| $48.08 | 99.3c | 99.7c | clima_cierre |  | Will the highest temperature in London be 13°C on December 30? |
| $47.98 | 99.3c | 99.9c | clima_cierre |  | Will the highest temperature in Paris be 12°C on December 30? |
| $48.08 | 97.0c | 98.5c | deportes_ganador |  | Toledo Rockets vs. Michigan Wolverines |
| $48.09 | 98.0c | 98.8c | deportes_ganador |  | Culver-Stockton Wildcats vs. Western Illinois Leathernecks |
| $48.25 | 98.6c | 98.6c | cripto_cierre |  | XRP Up or Down - December 30, 2:00PM-2:05PM ET |
| $48.07 | 97.5c | 95.5c | deportes_ganador |  | Fordham Rams vs. Rhode Island Rams (W) |
| $44.42 | 98.8c | 98.5c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $6.37 | 98.2c | 98.0c | deportes_ganador |  | Gardner-Webb Runnin' Bulldogs vs. Radford Highlanders (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8949 | sin dato: 0 | abiertas: 670 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4548 | 51 | 99.03c | 99.27% | +0.25 pts | +0.01 a +0.49 | 33 |
| clima_cierre | tocadas | 2504 | 49 | 98.78c | 98.84% | +0.06 pts | -0.34 a +0.45 | 29 |
| cripto_cierre | todas | 3050 | 216 | 98.80c | 99.64% | +0.84 pts | +0.52 a +1.15 | 11 |
| cripto_cierre | tocadas | 2091 | 148 | 98.67c | 99.47% | +0.80 pts | +0.34 a +1.26 | 11 |
| deportes_ganador | todas | 422 | 152 | 98.43c | 99.53% | +1.10 pts | +0.44 a +1.75 | 2 |
| deportes_ganador | tocadas | 302 | 132 | 98.29c | 99.67% | +1.38 pts | +0.72 a +2.04 | 1 |
| otros_cierre | todas | 929 | 70 | 98.87c | 100.00% | +1.13 pts | +1.00 a +1.25 | 0 |
| otros_cierre | tocadas | 642 | 65 | 98.70c | 100.00% | +1.30 pts | +1.21 a +1.40 | 0 |
| TOTAL | todas | 8949 | 489 | 98.91c | 99.49% | +0.58 pts | +0.40 a +0.76 | 46 |
| TOTAL | tocadas | 5539 | 394 | 98.71c | 99.26% | +0.55 pts | +0.29 a +0.82 | 41 |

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
