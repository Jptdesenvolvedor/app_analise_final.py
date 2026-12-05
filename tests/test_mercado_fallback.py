import sys
import types

from analise import mercado


def _yf_falhando(monkeypatch):
    fake = types.ModuleType("yfinance")
    chamadas = []

    def screen(*a, **k):
        chamadas.append(1)
        raise RuntimeError("bloqueado")

    class T:
        def __init__(self, t):
            self.fast_info = {"market_cap": 1e12}
    fake.screen, fake.Ticker, fake.EquityQuery = screen, T, lambda *a, **k: None
    monkeypatch.setitem(sys.modules, "yfinance", fake)
    monkeypatch.setattr("time.sleep", lambda s: None)
    return chamadas


def test_screener_falha_tenta_de_novo_e_usa_lista_fixa_com_nomes(monkeypatch):
    chamadas = _yf_falhando(monkeypatch)
    top, ao_vivo = mercado.buscar_top(5)
    assert not ao_vivo and len(chamadas) == 3
    assert top[0]["ticker"] == "NVDA" and top[0]["nome"] == "NVIDIA" and top[0]["cap"] == 1e12


def test_lista_fixa_cobre_todos_os_tickers():
    assert set(mercado.FALLBACK) <= set(mercado.NOMES_FALLBACK)
