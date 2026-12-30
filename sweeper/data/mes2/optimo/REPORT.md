# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 19.3 de 28 | corridas: 498
- Dias efectivos (con datos para ver llenados): 14.7 de 19.3
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 141 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 106 corridas
- Capital inicial: $1,000.00 | valor actual: $963.94 | P&L: $-36.06 (-3.61%)
- Efectivo libre: $195.55 | en ordenes abiertas: $297.34 (9) | en posiciones: $472.30 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 774 colocadas, 129 llenadas, 289 tocadas sin llenarse (sorteo 30%), 347 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 25 | 98.88c | 95.86% | 80.5-99.3% | -3.03 pts | $-37.96 | 0.91 |
| cripto_cierre | 35 | 99.06c | 97.02% | 85.5-99.5% | -2.04 pts | $-35.60 | 0.20 |
| deportes_ganador | 33 | 98.23c | 100.00% | 89.6-100.0% | +1.77 pts | $+28.68 | 0.53 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 119 | 98.82c | 98.24% | 94.1-99.5% | -0.58 pts | $-34.81 | 0.54 |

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
| $38.93 | 97.8c | 99.8c | cripto_cierre |  | Solana Up or Down - December 30, 12:00AM-4:00AM ET |
| $48.08 | 99.3c | 98.7c | clima_cierre |  | Will the highest temperature in London be 10°C on December 30? |
| $48.08 | 99.3c | 99.5c | clima_cierre |  | Will the highest temperature in London be 13°C on December 30? |
| $47.98 | 99.3c | 98.5c | clima_cierre |  | Will the highest temperature in Paris be 12°C on December 30? |
| $47.99 | 99.1c | 99.6c | clima_cierre |  | Will the highest temperature in Seoul (Incheon) be 7°C on December 30? |
| $48.08 | 97.0c | 97.5c | deportes_ganador |  | Toledo Rockets vs. Michigan Wolverines |
| $48.09 | 98.0c | 98.8c | deportes_ganador |  | Culver-Stockton Wildcats vs. Western Illinois Leathernecks |
| $44.42 | 98.8c | 98.5c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8742 | sin dato: 0 | abiertas: 496 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4441 | 49 | 99.02c | 99.26% | +0.23 pts | -0.02 a +0.48 | 33 |
| clima_cierre | tocadas | 2443 | 47 | 98.78c | 98.81% | +0.03 pts | -0.37 a +0.43 | 29 |
| cripto_cierre | todas | 2957 | 208 | 98.80c | 99.63% | +0.83 pts | +0.51 a +1.16 | 11 |
| cripto_cierre | tocadas | 2049 | 144 | 98.67c | 99.46% | +0.79 pts | +0.32 a +1.26 | 11 |
| deportes_ganador | todas | 422 | 152 | 98.43c | 99.53% | +1.10 pts | +0.44 a +1.75 | 2 |
| deportes_ganador | tocadas | 302 | 132 | 98.29c | 99.67% | +1.38 pts | +0.72 a +2.04 | 1 |
| otros_cierre | todas | 922 | 69 | 98.87c | 100.00% | +1.13 pts | +1.01 a +1.25 | 0 |
| otros_cierre | tocadas | 635 | 64 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.41 | 0 |
| TOTAL | todas | 8742 | 478 | 98.90c | 99.47% | +0.57 pts | +0.38 a +0.76 | 46 |
| TOTAL | tocadas | 5429 | 387 | 98.70c | 99.24% | +0.54 pts | +0.27 a +0.82 | 41 |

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
