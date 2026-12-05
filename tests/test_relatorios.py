from analise import relatorios


def test_ler_relatorio(tmp_path):
    (tmp_path / "a.md").write_text("# Titulo\n\n| x |\n", encoding="utf-8")
    (tmp_path / "vazio.md").write_text("  \n", encoding="utf-8")
    assert relatorios.ler("a", tmp_path).startswith("# Titulo")
    assert relatorios.ler("vazio", tmp_path) is None and relatorios.ler("nao_existe", tmp_path) is None


def test_relatorios_publicados_existem():
    assert relatorios.ler("temas") and relatorios.ler("crashes")
