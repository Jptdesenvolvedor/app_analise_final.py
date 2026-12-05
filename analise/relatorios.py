"""Relatórios gerados pelo Robo Trade (radar de temas e estudo de crashes), exibidos como páginas do app.

Os arquivos em `analise/dados/*.md` são gravados pelo robô (etapa diária de atualização) e enviados ao GitHub;
o app só lê e mostra. Nada aqui consulta a rede.
"""
from __future__ import annotations

from pathlib import Path

PASTA = Path(__file__).with_name("dados")


def ler(nome: str, pasta: Path = PASTA) -> str | None:
    """Texto do relatório `nome` (sem extensão) ou None se não existir/estiver vazio."""
    try:
        txt = (pasta / f"{nome}.md").read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return txt or None
