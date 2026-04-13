def clasificar_incidente(texto):
    texto = texto.lower()

    if "sql" in texto or "db" in texto:
        return "base de datos", "alta"
    elif "red" in texto:
        return "red", "media"
    elif "server" in texto:
        return "servidor", "alta"
    else:
        return "otro", "baja"