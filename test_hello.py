from hello import health, saudacao


def test_health() -> None:
    assert health()["status"] == "ok"


def test_saudacao_padrao() -> None:
    assert saudacao("   ") == "Olá, NexoGov!"
