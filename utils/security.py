import bcrypt


def hash_password(password: str) -> str:
    """
    Génère un hash bcrypt sécurisé
    """
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    """
    Vérifie un mot de passe avec son hash
    """
    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8")
    )
