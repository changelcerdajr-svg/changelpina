# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 5.2 de 28 | corridas: 111
- Capital inicial: $1,000.00 | valor actual: $1,003.53 | P&L: $+3.53 (+0.35%)
- Efectivo libre: $202.78 | en ordenes abiertas: $651.17 (13) | en posiciones: $150.40 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 175 colocadas, 11 llenadas, 17 tocadas sin llenarse (sorteo 30%), 134 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 2 | 99.20c | 100.00% | 34.2-100.0% | +0.80 pts | $+0.81 | 0.08 |
| deportes_ganador | 2 | 99.05c | 100.00% | 34.2-100.0% | +0.95 pts | $+0.97 | 0.25 |
| otros_cierre | 4 | 98.73c | 100.00% | 51.0-100.0% | +1.27 pts | $+2.59 | 0.14 |
| TOTAL | 8 | 98.93c | 100.00% | 67.6-100.0% | +1.07 pts | $+4.36 | 0.15 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 99.3c | 99.5c | deportes_ganador |  | Campbell Fighting Camels vs. Duke Blue Devils |
| $50.18 | 99.4c | 99.7c | cripto_cierre |  | Will Bitcoin reach $49,000 on December 15? |
| $50.22 | 97.5c | 95.5c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1954 | abiertas: 472 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 873 | 98.91c | 99.31% | +0.40 pts | -0.14 a +0.95 | 6 |
| clima_cierre | tocadas | 457 | 98.65c | 98.69% | +0.04 pts | -1.01 a +1.08 | 6 |
| cripto_cierre | todas | 780 | 98.86c | 100.00% | +1.14 pts | +1.08 a +1.19 | 0 |
| cripto_cierre | tocadas | 612 | 98.76c | 100.00% | +1.24 pts | +1.18 a +1.31 | 0 |
| deportes_ganador | todas | 104 | 98.53c | 100.00% | +1.47 pts | +1.33 a +1.61 | 0 |
| deportes_ganador | tocadas | 66 | 98.34c | 100.00% | +1.66 pts | +1.48 a +1.83 | 0 |
| otros_cierre | todas | 197 | 98.85c | 100.00% | +1.15 pts | +1.06 a +1.23 | 0 |
| otros_cierre | tocadas | 127 | 98.65c | 100.00% | +1.35 pts | +1.25 a +1.44 | 0 |
| TOTAL | todas | 1954 | 98.87c | 99.69% | +0.83 pts | +0.58 a +1.07 | 6 |
| TOTAL | tocadas | 1262 | 98.69c | 99.52% | +0.84 pts | +0.46 a +1.22 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 8 operaciones cerradas en 5.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
