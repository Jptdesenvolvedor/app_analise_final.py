# Grandes crashes dos EUA (S&P 500 desde 1950) | gerado em 05/12/2026

> Aprendizado: **nao e previsao**. Amostra pequena, cada crash tem causa propria, indice de preco sem dividendos. O contexto de cada crash e curado manualmente (sem noticias coletadas na epoca): conferir fontes antes de citar.

- Episodios com queda >= 15%: **15** | bear markets (>= 20%): **11** | dados: 1950 a 04/12/2026

## Episodios

| Pico | Fundo | Queda | Dias ate o fundo | Dias ate recuperar | VIX no pico | Dist. SMA200 no pico | Retorno 12m antes | Contexto |
|---|---|---|---|---|---|---|---|---|
| 1956-08-03 | 1957-10-22 | -21% | 445 | 782 | - | +8% | +17% | Recessao de 1957 |
| 1961-12-12 | 1962-06-26 | -28% | 196 | 630 | - | +8% | +28% | Flash crash de 1962 |
| 1966-02-09 | 1966-10-07 | -22% | 240 | 449 | - | +5% | +9% | Aperto de credito de 1966 |
| 1968-11-29 | 1970-05-26 | -36% | 543 | 1193 | - | +11% | +15% | Fim do boom dos anos 60 |
| 1973-01-11 | 1974-10-03 | -48% | 630 | 2744 | - | +9% | +16% | Crise do petroleo e Watergate |
| 1980-11-28 | 1982-08-12 | -27% | 622 | 705 | - | +19% | +32% | Aperto do Volcker |
| 1987-08-25 | 1987-12-04 | -34% | 101 | 701 | - | +18% | +33% | Black Monday |
| 1990-07-16 | 1990-10-11 | -20% | 87 | 212 | 17 | +7% | +11% | Guerra do Golfo e S&L |
| 1998-07-17 | 1998-08-31 | -19% | 45 | 129 | 16 | +15% | +27% | Russia e LTCM |
| 2000-03-24 | 2002-10-09 | -49% | 929 | 2623 | 23 | +11% | +19% | Estouro da bolha da internet |
| 2007-10-09 | 2009-03-09 | -57% | 517 | 1997 | 16 | +6% | +16% | Crise financeira global |
| 2018-09-20 | 2018-12-24 | -20% | 95 | 215 | 12 | +7% | +17% | Queda do 4o tri de 2018 |
| 2020-02-19 | 2020-03-23 | -34% | 33 | 181 | 14 | +11% | +22% | Crash da covid |
| 2022-01-03 | 2022-10-12 | -25% | 282 | 746 | 17 | +9% | +30% | Bear market de 2022 |
| 2025-02-19 | 2025-04-08 | -19% | 48 | 128 | 15 | +8% | +22% | Tarifas de 2025 |

## O que as regras do nucleo teriam feito

Regra SMA200 com banda de 2% (vira para BIL abaixo de -2%) e stop de 12% a partir do topo. 'Queda ate agir' = quanto o SPY ja tinha caido quando a regra reagiu.

| Pico | Queda total | SMA200 virou BIL em | Queda ate agir | Stop 12% em | Queda ate agir |
|---|---|---|---|---|---|
| 1956-08-03 | -21% | 1956-09-25 | -8% | 1957-02-07 | -12% |
| 1961-12-12 | -28% | 1962-04-26 | -8% | 1962-05-10 | -12% |
| 1966-02-09 | -22% | 1966-03-15 | -7% | 1966-08-01 | -12% |
| 1968-11-29 | -36% | 1969-02-24 | -9% | 1969-07-14 | -13% |
| 1973-01-11 | -48% | 1973-03-22 | -9% | 1973-05-17 | -12% |
| 1980-11-28 | -27% | 1981-07-02 | -8% | 1981-08-27 | -12% |
| 1987-08-25 | -34% | 1987-10-16 | -16% | 1987-10-16 | -16% |
| 1990-07-16 | -20% | 1990-08-06 | -9% | 1990-08-21 | -13% |
| 1998-07-17 | -19% | 1998-08-28 | -13% | 1998-08-27 | -12% |
| 2000-03-24 | -49% | 2000-10-06 | -8% | 2000-10-12 | -13% |
| 2007-10-09 | -57% | 2007-11-09 | -7% | 2008-01-16 | -12% |
| 2018-09-20 | -20% | 2018-10-24 | -9% | 2018-12-17 | -13% |
| 2020-02-19 | -34% | 2020-02-27 | -12% | 2020-02-27 | -12% |
| 2022-01-03 | -25% | 2022-01-27 | -10% | 2022-03-07 | -12% |
| 2025-02-19 | -19% | 2025-03-10 | -9% | 2025-04-03 | -12% |

- Mediana da queda ate o sinal SMA200 agir: **-9%**; em 15 de 15 episodios o sinal agiu antes do fundo (nos demais o fundo veio antes do sinal).

## O outro lado: alarmes falsos da regra SMA200

Desde 1950, o nucleo foi para BIL **63 vezes**: 24 dentro de um crash >= 15% e **39 fora** (falsos alarmes). Retorno do indice enquanto o robo ficou em BIL (negativo = a saida ajudou):

| Tipo | Vezes | Mediana do retorno do indice | Pior / melhor |
|---|---|---|---|
| Dentro de crash | 24 | +2.2% | -34.7% / +7.0% |
| Falso alarme | 39 | +4.8% | -4.9% / +8.2% |

- A regra protege nos crashes, mas custa nos falsos alarmes (ficar em BIL enquanto o mercado sobe). O saldo depende de quanto cada lado pesa: veja o backtest do nucleo antes de concluir.

## O que o ambiente tinha em comum no pico

- Retorno medio dos 12 meses antes do pico: mediana **+19%** (em 15 episodios); distancia da SMA200 no pico: mediana **+9%**.
- VIX no pico: mediana **16** (8 episodios com VIX, a partir de 1990): picos costumam vir com volatilidade BAIXA, nao alta - o VIX so dispara durante a queda.
- Duracao ate o fundo: mediana **240 dias**; recuperacao do topo: mediana **701 dias** (os ainda nao recuperados ficam fora).
- Quedas rapidas (fundo em ate 60 dias): 3 de 15 - nesses casos a media de 200 dias reage depois do pior.

## Os 12 piores pregoes

| Data | Queda no dia |
|---|---|
| 1987-10-19 | -20.5% |
| 2020-03-16 | -12.0% |
| 2020-03-12 | -9.5% |
| 2008-10-15 | -9.0% |
| 2008-12-01 | -8.9% |
| 2008-09-29 | -8.8% |
| 1987-10-26 | -8.3% |
| 2008-10-09 | -7.6% |
| 2020-03-09 | -7.6% |
| 1997-10-27 | -6.9% |
| 1998-08-31 | -6.8% |
| 1988-01-08 | -6.8% |

## Contexto curado dos bear markets (>= 20%)

- **1956-08**, -21% em 445 dias: **Recessao de 1957**. Gatilhos: Aperto do Fed, recessao de 1957-58, crise de Suez.
- **1961-12**, -28% em 196 dias: **Flash crash de 1962**. Gatilhos: Choque do aco com Kennedy, valuations altas do 'Go-Go', queda de pequenos.
- **1966-02**, -22% em 240 dias: **Aperto de credito de 1966**. Gatilhos: Fed subindo juros contra a inflacao do Vietna, credit crunch, queda de lucros.
- **1968-11**, -36% em 543 dias: **Fim do boom dos anos 60**. Gatilhos: Inflacao do Vietna, aperto monetario, recessao de 1969-70.
- **1973-01**, -48% em 630 dias: **Crise do petroleo e Watergate**. Gatilhos: Embargo da OPEP, inflacao, fim de Bretton Woods, Nifty Fifty, Watergate, recessao.
- **1980-11**, -27% em 622 dias: **Aperto do Volcker**. Gatilhos: Juros do Fed acima de 15%, recessao dupla 1980-82.
- **1987-08**, -34% em 101 dias: **Black Monday**. Gatilhos: Juros e dolar em alta, venda programada (portfolio insurance), queda de 20,5% em 19/10/1987.
- **2000-03**, -49% em 929 dias: **Estouro da bolha da internet**. Gatilhos: Valuations extremos em tecnologia, Fed subindo juros, depois 11/09 e escandalos contabeis (Enron).
- **2007-10**, -57% em 517 dias: **Crise financeira global**. Gatilhos: Credito imobiliario subprime, Bear Stearns, Lehman (09/2008), congelamento do credito.
- **2020-02**, -34% em 33 dias: **Crash da covid**. Gatilhos: Pandemia, lockdowns, queda de 34% em 33 dias (a mais rapida da historia), resposta fiscal/monetaria maciça.
- **2022-01**, -25% em 282 dias: **Bear market de 2022**. Gatilhos: Inflacao de 40 anos, Fed subindo juros de 0 a 4,5%, guerra na Ucrania, queda de tecnologia.

## Hoje, para comparacao (nao e previsao)

- S&P 500 em 04/12/2026: -6.7% do topo historico, -1.0% da SMA200, retorno 12m +6.5%, VIX 22.
- Estado do nucleo pela regra: **BIL**.