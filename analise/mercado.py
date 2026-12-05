"""Visão geral do mercado dos EUA: as maiores empresas listadas, com o sinal de decisão de cada uma.

A seleção (`selecionar_top`), o resumo por ação (`resumo_ticker`) e a amplitude (`amplitude`) não dependem da rede,
para serem testáveis; `buscar_top` e `baixar_lote` são a camada fina com o `yfinance`.
"""

from __future__ import annotations

import json
import logging
import re
from pathlib import Path

import numpy as np
import pandas as pd

from .data import normalizar_colunas, preencher_ultimo_dia
from .indicators import calcular_indicadores
from .premercado import montar_sessao
from .sinal import calcular_decisao, tendencia_longa

logger = logging.getLogger(__name__)

INDICES = {"^GSPC": "S&P 500", "^IXIC": "Nasdaq", "^DJI": "Dow Jones"}

# ações preferenciais (-PC), warrants (-WS), units (-U) e rights (-R) não são "a empresa"
RE_NAO_ORDINARIA = re.compile(r"-(P[A-Z]?|W[A-Z]?|U|R)$")
RE_SUFIXOS = re.compile(r"\b(inc|incorporated|corp|corporation|company|co|ltd|limited|plc|holdings?|ordinary shares?|"
                        r"common stock|adr|ads|sponsored|class [a-z]|series [a-z]|new)\b")

# Plano B se o screener do Yahoo falhar (ordem aproximada por valor de mercado)
FALLBACK = ["NVDA", "AAPL", "MSFT", "GOOGL", "AMZN", "META", "AVGO", "TSLA", "BRK-B", "LLY", "WMT", "JPM", "V",
            "ORCL", "MA", "XOM", "NFLX", "COST", "JNJ", "HD", "PLTR", "ABBV", "BAC", "PG", "CVX", "UNH", "KO", "GE",
            "CSCO", "TMUS", "WFC", "AMD", "PM", "MS", "IBM", "ABT", "CRM", "LIN", "AXP", "MCD", "DIS", "GS", "MRK",
            "T", "RTX", "UBER", "NOW", "PEP", "CAT", "INTU", "VZ", "BKNG", "TSM", "ASML"]

ACAO_ICONE = {"COMPRAR": "▲", "MANTER": "●", "AGUARDAR": "◆", "REDUZIR": "▼", "VENDER": "▼"}


# --------------------------------------------------------------------------- #
# Seleção das maiores empresas
# --------------------------------------------------------------------------- #
def chave_empresa(nome: str) -> str:
    """Nome sem sufixos legais e classes de ação: GOOGL e GOOG ('Alphabet Inc.') dão a mesma chave."""
    n = re.sub(r"[^\w\s]", " ", (nome or "").lower())
    return re.sub(r"\s+", " ", RE_SUFIXOS.sub(" ", n)).strip()


def selecionar_top(quotes: list[dict], n: int = 50) -> list[dict]:
    """As `n` maiores EMPRESAS por valor de mercado: tira preferenciais/warrants e deixa uma ação por empresa
    (a de maior volume entre as classes). Cada item: ticker, nome, cap, bolsa."""
    candidatas = []
    for q in quotes:
        sym, cap = str(q.get("symbol") or ""), q.get("marketCap")
        if q.get("quoteType", "EQUITY") != "EQUITY" or not sym or RE_NAO_ORDINARIA.search(sym):
            continue
        if not isinstance(cap, (int, float)) or not cap > 0 or np.isnan(cap):
            continue
        sess = montar_sessao(q)                           # pré-mercado / after-hours já vêm no screener
        candidatas.append({"ticker": sym, "nome": q.get("shortName") or q.get("longName") or sym, "cap": float(cap),
                           "bolsa": q.get("exchange", ""), "volume": float(q.get("averageDailyVolume3Month") or 0),
                           "sessao": sess.estado, "ext_preco": sess.preco_estendido, "ext_var": sess.var_estendida})
    melhor: dict[str, dict] = {}
    for c in candidatas:                                  # uma por empresa: a classe mais negociada
        k = chave_empresa(c["nome"]) or c["ticker"]
        if k not in melhor or c["volume"] > melhor[k]["volume"]:
            melhor[k] = c
    top = sorted(melhor.values(), key=lambda c: -c["cap"])[:n]
    return [{k: v for k, v in c.items() if k != "volume"} for c in top]


NOMES_FALLBACK = {
    "NVDA": "NVIDIA", "AAPL": "Apple", "MSFT": "Microsoft", "GOOGL": "Alphabet", "AMZN": "Amazon", "META": "Meta Platforms",
    "AVGO": "Broadcom", "TSLA": "Tesla", "BRK-B": "Berkshire Hathaway", "LLY": "Eli Lilly", "WMT": "Walmart",
    "JPM": "JPMorgan Chase", "V": "Visa", "ORCL": "Oracle", "MA": "Mastercard", "XOM": "Exxon Mobil", "NFLX": "Netflix",
    "COST": "Costco", "JNJ": "Johnson & Johnson", "HD": "Home Depot", "PLTR": "Palantir", "ABBV": "AbbVie",
    "BAC": "Bank of America", "PG": "Procter & Gamble", "CVX": "Chevron", "UNH": "UnitedHealth", "KO": "Coca-Cola",
    "GE": "GE Aerospace", "CSCO": "Cisco", "TMUS": "T-Mobile US", "WFC": "Wells Fargo", "AMD": "AMD",
    "PM": "Philip Morris", "MS": "Morgan Stanley", "IBM": "IBM", "ABT": "Abbott", "CRM": "Salesforce", "LIN": "Linde",
    "AXP": "American Express", "MCD": "McDonald's", "DIS": "Disney", "GS": "Goldman Sachs", "MRK": "Merck",
    "T": "AT&T", "RTX": "RTX", "UBER": "Uber", "NOW": "ServiceNow", "PEP": "PepsiCo", "CAT": "Caterpillar",
    "INTU": "Intuit", "VZ": "Verizon", "BKNG": "Booking Holdings", "TSM": "TSMC", "ASML": "ASML"}


ARQUIVO_TOP = Path(__file__).with_name("top_salvo.json")


def carregar_top_salvo(n: int, arquivo: Path = ARQUIVO_TOP) -> list[dict] | None:
    """Ranking gravado por `atualizar_top.py` (rodado onde o screener funciona); None se não existir/for curto."""
    try:
        emp = json.loads(arquivo.read_text(encoding="utf-8"))["empresas"]
        emp = [e for e in emp if e.get("ticker") and e.get("nome")]
        return [{"ticker": e["ticker"], "nome": e["nome"], "cap": e.get("cap"), "bolsa": e.get("bolsa", "")}
                for e in emp[:n]] if len(emp) >= min(n, 20) else None
    except Exception as e:
        logger.warning("ranking salvo indisponivel: %r", e)
        return None


def _lista_fixa(n: int) -> list[dict]:
    """Plano B: ranking salvo (ou a lista escrita à mão) e valor de mercado em melhor esforço (fast_info)."""
    base = carregar_top_salvo(n) or [{"ticker": t, "nome": NOMES_FALLBACK.get(t, t), "cap": None, "bolsa": ""}
                                     for t in FALLBACK[:n]]
    cap: dict[str, float | None] = {}
    try:
        import yfinance as yf
        from concurrent.futures import ThreadPoolExecutor

        def um(t: str):
            try:
                v = yf.Ticker(t).fast_info["market_cap"]
                return t, float(v) if v else None
            except Exception as e:
                logger.warning("fast_info %s falhou: %r", t, e)
                return t, None
        with ThreadPoolExecutor(8) as ex:
            cap = dict(ex.map(um, [e["ticker"] for e in base]))
    except Exception as e:
        logger.warning("valor de mercado do plano B indisponivel: %r", e)
    return [{**e, "cap": cap.get(e["ticker"]) or e["cap"]} for e in base]


def buscar_top(n: int = 50, tentativas: int = 3) -> tuple[list[dict], bool]:
    """(empresas, ao_vivo). Usa o screener do Yahoo (com novas tentativas); se falhar, devolve a lista fixa (ao_vivo=False)."""
    import time
    for i in range(tentativas):
        try:
            import yfinance as yf
            from yfinance import EquityQuery

            q = EquityQuery("and", [EquityQuery("eq", ["region", "us"]), EquityQuery("is-in", ["exchange", "NMS", "NYQ"])])
            quotes = yf.screen(q, sortField="intradaymarketcap", sortAsc=False, size=min(250, n * 2 + 30)).get("quotes", [])
            top = selecionar_top(quotes, n)
            if len(top) >= min(n, 20):
                return top, True
            logger.warning("screener devolveu so %d empresas validas (tentativa %d)", len(top), i + 1)
        except Exception as e:
            logger.warning("screener do Yahoo falhou (tentativa %d/%d): %r", i + 1, tentativas, e)
        if i < tentativas - 1:
            time.sleep(1.5 * (i + 1))
    return _lista_fixa(n), False


# --------------------------------------------------------------------------- #
# Análise de cada ação
# --------------------------------------------------------------------------- #
def resumo_ticker(df: pd.DataFrame) -> dict | None:
    """Preço, variações, sinal de decisão e tendência de longo prazo de uma ação (df com Open/High/Low/Close/Volume)."""
    df = normalizar_colunas(df)
    if len(df) < 30:
        return None
    ind = calcular_indicadores(df)
    d = calcular_decisao(ind)
    c = ind["Close"]
    ma200 = c.rolling(200).mean().iloc[-1]
    longa = tendencia_longa(c)
    return {
        "preco": float(c.iloc[-1]),
        "var_dia": float(c.iloc[-1] / c.iloc[-2] - 1) if len(c) > 1 else np.nan,
        "var_mes": float(c.iloc[-1] / c.iloc[-22] - 1) if len(c) > 22 else np.nan,
        "var_ano": float(c.iloc[-1] / c.iloc[-253] - 1) if len(c) > 253 else np.nan,
        "acao": d.acao, "score": float(d.score), "confianca": d.confianca,
        "tendencia": longa.rotulo, "tendencia_dir": longa.direcao,
        "dist_ma200": float(c.iloc[-1] / ma200 - 1) if not np.isnan(ma200) else np.nan,
    }


def baixar_lote(tickers: list[str], periodo: str = "2y") -> dict[str, pd.DataFrame]:
    """Baixa o histórico de várias ações de uma vez; devolve {ticker: DataFrame} só dos que vieram."""
    import yfinance as yf

    raw = yf.download(tickers, period=periodo, interval="1d", group_by="ticker", auto_adjust=False,
                      progress=False, threads=True)
    intra = None
    out = {}
    for t in tickers:
        try:
            bruto = raw[t] if isinstance(raw.columns, pd.MultiIndex) else raw
            if len(bruto) and pd.isna(bruto["Close"].iloc[-1]):      # Yahoo: linha do dia em branco -> usa o intradiário
                if intra is None:                                    # uma única consulta para todos os tickers
                    intra = yf.download(tickers, period="2d", interval="5m", group_by="ticker", auto_adjust=False,
                                        progress=False, threads=True)
                bruto = preencher_ultimo_dia(bruto, intra[t] if isinstance(intra.columns, pd.MultiIndex) else intra)
            df = normalizar_colunas(bruto)
        except KeyError:
            continue
        if not df.empty:
            out[t] = df
    return out


def montar_tabela(top: list[dict], dados: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Tabela final na ordem do valor de mercado (posição 1 = maior). Ações sem dados ficam de fora."""
    linhas = []
    for pos, emp in enumerate(top, start=1):
        r = resumo_ticker(dados[emp["ticker"]]) if emp["ticker"] in dados else None
        if r is None:
            continue
        linhas.append({"posicao": pos, "ticker": emp["ticker"], "empresa": emp["nome"], "cap": emp["cap"],
                       "sessao": emp.get("sessao"), "ext_preco": emp.get("ext_preco"),
                       "ext_var": emp.get("ext_var"), **r})
    return pd.DataFrame(linhas)


def resumo_indices(periodo: str = "2y") -> pd.DataFrame:
    """Preço, variação do dia e tendência de longo prazo dos principais índices."""
    dados = baixar_lote(list(INDICES), periodo)
    linhas = []
    for sim, nome in INDICES.items():
        r = resumo_ticker(dados[sim]) if sim in dados else None
        if r:
            linhas.append({"indice": nome, "ticker": sim, **r})
    return pd.DataFrame(linhas)


# --------------------------------------------------------------------------- #
# Amplitude
# --------------------------------------------------------------------------- #
def amplitude(tabela: pd.DataFrame, n_destaques: int = 5) -> dict:
    """Panorama das empresas da tabela: quantas em cada sinal, % acima da MA200, % em alta no dia e destaques."""
    if tabela.empty:
        return {"n": 0, "por_sinal": {}, "pct_acima_ma200": None, "pct_alta_dia": None, "maiores_altas": [],
                "maiores_quedas": []}
    por_sinal = {a: int((tabela["acao"] == a).sum()) for a in ("COMPRAR", "MANTER", "AGUARDAR", "REDUZIR", "VENDER")}
    dist = tabela["dist_ma200"].dropna()
    dia = tabela["var_dia"].dropna()
    ordenado = tabela.dropna(subset=["var_dia"]).sort_values("var_dia")
    return {
        "n": len(tabela), "por_sinal": por_sinal,
        "pct_acima_ma200": float((dist > 0).mean()) if len(dist) else None,
        "pct_alta_dia": float((dia > 0).mean()) if len(dia) else None,
        "maiores_altas": ordenado.tail(n_destaques).iloc[::-1][["ticker", "var_dia"]].to_dict("records"),
        "maiores_quedas": ordenado.head(n_destaques)[["ticker", "var_dia"]].to_dict("records"),
    }


def leitura_mercado(a: dict) -> str:
    """Frase curta sobre o fôlego do mercado (amplitude), sem prometer nada."""
    p = a.get("pct_acima_ma200")
    if p is None:
        return ""
    if p >= 0.70:
        base = f"Mercado com bom fôlego: {p:.0%} das maiores empresas estão acima da média de 200 dias."
    elif p >= 0.40:
        base = f"Mercado dividido: {p:.0%} das maiores empresas estão acima da média de 200 dias."
    else:
        base = f"Mercado fraco: só {p:.0%} das maiores empresas estão acima da média de 200 dias."
    return base
