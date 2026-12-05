"""Grava o ranking das maiores empresas em analise/top_salvo.json (plano B do app quando o Yahoo bloqueia a nuvem).

Rode onde o screener funciona (seu PC):  python atualizar_top.py   e depois faça commit/push do arquivo.
"""
import json
from datetime import datetime
from pathlib import Path

from analise import mercado

top, ao_vivo = mercado.buscar_top(60)
if not ao_vivo:
    raise SystemExit("Screener do Yahoo indisponível agora; nada foi gravado.")
dados = {"gerado_em": datetime.now().isoformat(timespec="seconds"),
         "empresas": [{k: e[k] for k in ("ticker", "nome", "cap", "bolsa")} for e in top]}
Path(mercado.ARQUIVO_TOP).write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(top)} empresas gravadas em {mercado.ARQUIVO_TOP}")
