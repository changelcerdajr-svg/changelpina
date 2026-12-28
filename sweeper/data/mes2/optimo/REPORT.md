# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 17.9 de 28 | corridas: 461
- Dias efectivos (con datos para ver llenados): 13.3 de 17.9
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 78 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 69 corridas
- Capital inicial: $1,000.00 | valor actual: $948.13 | P&L: $-51.87 (-5.19%)
- Efectivo libre: $210.13 | en ordenes abiertas: $449.47 (10) | en posiciones: $300.53 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 714 colocadas, 115 llenadas, 268 tocadas sin llenarse (sorteo 30%), 321 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 21 | 98.83c | 95.11% | 77.3-99.2% | -3.72 pts | $-39.54 | 0.85 |
| cripto_cierre | 31 | 99.05c | 96.73% | 83.8-99.4% | -2.32 pts | $-36.88 | 0.20 |
| deportes_ganador | 29 | 98.20c | 100.00% | 88.3-100.0% | +1.80 pts | $+26.47 | 0.51 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 107 | 98.81c | 98.08% | 93.4-99.5% | -0.73 pts | $-39.88 | 0.52 |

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
| $5.85 | 99.5c | 99.5c | cripto_cierre |  | Will Bitcoin reach $52,000 on December 28? |
| $46.90 | 99.3c | 99.6c | clima_cierre |  | Will the highest temperature in London be 10°C on December 29? |
| $5.99 | 98.4c | 98.4c | deportes_ganador |  | South Carolina State Bulldogs vs. South Carolina Gamecocks |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7966 | sin dato: 0 | abiertas: 602 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4049 | 47 | 99.02c | 99.28% | +0.26 pts | +0.00 a +0.52 | 29 |
| clima_cierre | tocadas | 2228 | 44 | 98.78c | 98.79% | +0.01 pts | -0.43 a +0.45 | 27 |
| cripto_cierre | todas | 2739 | 189 | 98.80c | 99.60% | +0.80 pts | +0.45 a +1.15 | 11 |
| cripto_cierre | tocadas | 1918 | 133 | 98.67c | 99.43% | +0.75 pts | +0.25 a +1.26 | 11 |
| deportes_ganador | todas | 364 | 137 | 98.41c | 99.45% | +1.04 pts | +0.28 a +1.79 | 2 |
| deportes_ganador | tocadas | 263 | 119 | 98.27c | 99.62% | +1.35 pts | +0.59 a +2.11 | 1 |
| otros_cierre | todas | 814 | 64 | 98.91c | 100.00% | +1.09 pts | +0.96 a +1.23 | 0 |
| otros_cierre | tocadas | 546 | 59 | 98.72c | 100.00% | +1.28 pts | +1.17 a +1.38 | 0 |
| TOTAL | todas | 7966 | 437 | 98.91c | 99.47% | +0.57 pts | +0.37 a +0.77 | 42 |
| TOTAL | tocadas | 4955 | 355 | 98.71c | 99.21% | +0.51 pts | +0.21 a +0.81 | 39 |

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
