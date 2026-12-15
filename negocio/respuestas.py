"""Procesamiento comun de las solicitudes y respuestas HTTP."""

import requests

from auxiliares.info_app import (
    MSG_ERROR_CONEXION,
    MSG_ERROR_SERVIDOR,
    MSG_ERROR_SOLICITUD,
    MSG_ERROR_TIEMPO,
    MSG_EXITO,
    MSG_NO_ENCONTRADO,
    MSG_RESPUESTA_INVALIDA,
    TIEMPO_ESPERA,
)


def enviar(metodo, url, datos=None):
    """Envia la solicitud y devuelve (ok, mensaje, contenido)."""
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=TIEMPO_ESPERA)
    except requests.exceptions.Timeout:
        return False, MSG_ERROR_TIEMPO, None
    except requests.exceptions.RequestException:
        return False, MSG_ERROR_CONEXION, None
    return procesar_respuesta(respuesta)


def procesar_respuesta(respuesta):
    """Reconoce los codigos 2xx como exito e informa los errores."""
    codigo = respuesta.status_code
    if not 200 <= codigo < 300:
        if codigo == 404:
            mensaje = MSG_NO_ENCONTRADO
        elif codigo >= 500:
            mensaje = MSG_ERROR_SERVIDOR
        else:
            mensaje = MSG_ERROR_SOLICITUD
        return False, f"Error HTTP {codigo}: {mensaje}", None

    if not respuesta.content:
        return True, MSG_EXITO.format(codigo), {}
    try:
        contenido = respuesta.json()
    except ValueError:
        return False, MSG_RESPUESTA_INVALIDA, None
    return True, MSG_EXITO.format(codigo), contenido
