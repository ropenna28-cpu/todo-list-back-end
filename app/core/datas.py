from datetime import datetime, timezone

def agora_utc() -> datetime:
    """Devolve a data e hora atual em UTC, com timezone definido."""
    return datetime.now(timezone.utc)


def como_utc(valor: datetime) -> datetime:
    """Garante o fuso UTC em uma data.

    O SQLite devolve datas sem fuso (naive), mas a aplicação sempre grava em
    UTC. Aqui voltamos a marcar o fuso para poder comparar com `agora_utc()`.
    """
    return valor if valor.tzinfo else valor.replace(tzinfo=timezone.utc)
