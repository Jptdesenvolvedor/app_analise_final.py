import numpy as np
import pandas as pd

from analise.data import normalizar_colunas, preencher_ultimo_dia


def _diario():
    idx = pd.to_datetime(["2026-11-30", "2026-12-01"])
    return pd.DataFrame({"Open": [731.8, np.nan], "High": [735.7, np.nan], "Low": [728.8, np.nan],
                         "Close": [732.9, np.nan], "Volume": [59.9e6, 40.6e6]}, index=idx)


def _intra(dia="2026-12-01"):
    idx = pd.date_range(f"{dia} 09:30", periods=3, freq="5min", tz="America/New_York")
    return pd.DataFrame({"Open": [735.5, 737.0, 738.0], "High": [737.5, 739.0, 740.2], "Low": [733.4, 736.5, 737.9],
                         "Close": [737.0, 738.0, 739.1], "Volume": [1, 1, 1]}, index=idx)


def test_sem_preencher_o_dia_em_branco_e_descartado():
    assert normalizar_colunas(_diario())["Close"].iloc[-1] == 732.9


def test_preenche_o_ultimo_dia_com_o_intradiario():
    d = normalizar_colunas(preencher_ultimo_dia(_diario(), _intra()))
    ult = d.iloc[-1]
    assert d.index[-1] == pd.Timestamp("2026-12-01")
    assert (ult["Open"], ult["High"], ult["Low"], ult["Close"]) == (735.5, 740.2, 733.4, 739.1)


def test_intradiario_de_outro_dia_nao_e_usado():
    d = normalizar_colunas(preencher_ultimo_dia(_diario(), _intra("2026-11-30")))
    assert d["Close"].iloc[-1] == 732.9


def test_sem_intradiario_ou_dia_completo_nao_muda():
    assert preencher_ultimo_dia(_diario(), None).equals(_diario())
    ok = _diario().assign(Close=[732.9, 739.0], Open=[1, 2.0], High=[1, 2.0], Low=[1, 2.0])
    assert preencher_ultimo_dia(ok, _intra()).equals(ok)
