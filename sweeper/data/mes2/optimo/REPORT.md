# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 19.6 de 28 | corridas: 506
- Dias efectivos (con datos para ver llenados): 15.0 de 19.6
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 154 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 114 corridas
- Capital inicial: $1,000.00 | valor actual: $964.09 | P&L: $-35.91 (-3.59%)
- Efectivo libre: $195.49 | en ordenes abiertas: $235.18 (7) | en posiciones: $535.40 (12)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 785 colocadas, 132 llenadas, 296 tocadas sin llenarse (sorteo 30%), 350 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 25 | 98.88c | 95.86% | 80.5-99.3% | -3.03 pts | $-37.96 | 0.91 |
| cripto_cierre | 36 | 99.03c | 97.09% | 85.8-99.5% | -1.95 pts | $-34.73 | 0.19 |
| deportes_ganador | 33 | 98.23c | 100.00% | 89.6-100.0% | +1.77 pts | $+28.68 | 0.53 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 120 | 98.82c | 98.25% | 94.1-99.5% | -0.56 pts | $-33.93 | 0.53 |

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
| $47.98 | 99.3c | 99.8c | clima_cierre |  | Will the highest temperature in Paris be 12°C on December 30? |
| $47.99 | 99.1c | 99.6c | clima_cierre |  | Will the highest temperature in Seoul (Incheon) be 7°C on December 30? |
| $48.08 | 97.0c | 97.4c | deportes_ganador |  | Toledo Rockets vs. Michigan Wolverines |
| $47.59 | 99.9c | 99.7c | cripto_cierre |  | Will the price of Ethereum be above $1,300 on December 30? |
| $48.09 | 98.0c | 98.8c | deportes_ganador |  | Culver-Stockton Wildcats vs. Western Illinois Leathernecks |
| $48.07 | 97.5c | 97.0c | deportes_ganador |  | Fordham Rams vs. Rhode Island Rams (W) |
| $44.42 | 98.8c | 98.0c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $6.37 | 98.2c | 98.4c | deportes_ganador |  | Gardner-Webb Runnin' Bulldogs vs. Radford Highlanders (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8785 | sin dato: 0 | abiertas: 690 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4467 | 50 | 99.02c | 99.26% | +0.24 pts | -0.01 a +0.48 | 33 |
| clima_cierre | tocadas | 2458 | 48 | 98.78c | 98.82% | +0.04 pts | -0.36 a +0.44 | 29 |
| cripto_cierre | todas | 2968 | 211 | 98.79c | 99.63% | +0.84 pts | +0.51 a +1.16 | 11 |
| cripto_cierre | tocadas | 2054 | 145 | 98.67c | 99.46% | +0.79 pts | +0.32 a +1.26 | 11 |
| deportes_ganador | todas | 422 | 152 | 98.43c | 99.53% | +1.10 pts | +0.44 a +1.75 | 2 |
| deportes_ganador | tocadas | 302 | 132 | 98.29c | 99.67% | +1.38 pts | +0.72 a +2.04 | 1 |
| otros_cierre | todas | 928 | 69 | 98.88c | 100.00% | +1.13 pts | +1.00 a +1.25 | 0 |
| otros_cierre | tocadas | 641 | 64 | 98.70c | 100.00% | +1.30 pts | +1.20 a +1.40 | 0 |
| TOTAL | todas | 8785 | 482 | 98.90c | 99.48% | +0.57 pts | +0.39 a +0.76 | 46 |
| TOTAL | tocadas | 5455 | 389 | 98.70c | 99.25% | +0.54 pts | +0.27 a +0.82 | 41 |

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
