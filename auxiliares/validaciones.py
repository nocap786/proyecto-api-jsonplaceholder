"""Validaciones reutilizables. No interactuan con el usuario ni con la API."""

import re


def texto_valido(texto, maximo=500):
    """Texto no vacio y que no supera el largo maximo."""
    return bool(texto and texto.strip()) and len(texto.strip()) <= maximo


def correo_valido(correo):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correo or ""))


def url_valida(url):
    return bool(re.fullmatch(r"https?://[^\s]+", url or ""))
