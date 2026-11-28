"""Serviço demonstrativo Hello World — NexoGov Agent Factory."""


def health() -> dict[str, str]:
    return {"status": "ok", "service": "nexgov-hello-world"}


def saudacao(nome: str = "NexoGov") -> str:
    limpo = nome.strip() or "NexoGov"
    return f"Olá, {limpo}!"
