def validate_login(username: str, password: str) -> tuple[bool, str]:
    if not username or not password:
        return False, "Tous les champs sont obligatoires"

    if len(username) < 3:
        return False, "Nom d'utilisateur trop court"

    if len(password) < 4:
        return False, "Mot de passe trop court"

    return True, ""

