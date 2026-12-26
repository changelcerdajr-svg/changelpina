# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 15.8 de 28 | corridas: 402
- Dias efectivos (con datos para ver llenados): 11.1 de 15.8
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 20 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 10 corridas
- Capital inicial: $1,000.00 | valor actual: $1,004.06 | P&L: $+4.06 (+0.41%)
- Efectivo libre: $352.87 | en ordenes abiertas: $451.90 (9) | en posiciones: $200.98 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 635 colocadas, 98 llenadas, 233 tocadas sin llenarse (sorteo 30%), 295 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 16 | 98.69c | 93.54% | 71.7-98.9% | -5.15 pts | $-41.38 | 0.85 |
| cripto_cierre | 27 | 99.06c | 100.00% | 87.5-100.0% | +0.94 pts | $+12.72 | 0.21 |
| deportes_ganador | 27 | 98.16c | 100.00% | 87.5-100.0% | +1.84 pts | $+25.30 | 0.48 |
| otros_cierre | 24 | 99.21c | 100.00% | 86.2-100.0% | +0.79 pts | $+9.11 | 0.67 |
| TOTAL | 94 | 98.77c | 98.90% | 94.2-99.8% | +0.13 pts | $+5.74 | 0.51 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.21 | 99.6c | 99.7c | clima_cierre |  | Will the highest temperature in London be 10°C on December 26? |
| $50.21 | 99.7c | 99.2c | clima_cierre |  | Will the highest temperature in London be 11°C on December 26? |
| $50.28 | 99.8c | 97.0c | clima_cierre |  | Will it rain in Houston, TX on December 25? |
| $50.28 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 26, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6851 | sin dato: 0 | abiertas: 683 | abiertas mas de 7 dias despues de su fecha de fin: 1
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3340 | 40 | 99.01c | 99.13% | +0.12 pts | -0.15 a +0.40 | 29 |
| clima_cierre | tocadas | 1832 | 38 | 98.76c | 98.53% | -0.24 pts | -0.71 a +0.23 | 27 |
| cripto_cierre | todas | 2397 | 166 | 98.78c | 99.62% | +0.85 pts | +0.48 a +1.21 | 9 |
| cripto_cierre | tocadas | 1691 | 118 | 98.65c | 99.47% | +0.81 pts | +0.30 a +1.33 | 9 |
| deportes_ganador | todas | 355 | 132 | 98.41c | 99.44% | +1.03 pts | +0.25 a +1.80 | 2 |
| deportes_ganador | tocadas | 256 | 115 | 98.26c | 99.61% | +1.35 pts | +0.57 a +2.13 | 1 |
| otros_cierre | todas | 759 | 57 | 98.89c | 100.00% | +1.11 pts | +0.97 a +1.25 | 0 |
| otros_cierre | tocadas | 518 | 52 | 98.72c | 100.00% | +1.28 pts | +1.18 a +1.39 | 0 |
| TOTAL | todas | 6851 | 395 | 98.88c | 99.42% | +0.53 pts | +0.31 a +0.75 | 40 |
| TOTAL | tocadas | 4297 | 323 | 98.68c | 99.14% | +0.45 pts | +0.13 a +0.78 | 37 |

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
