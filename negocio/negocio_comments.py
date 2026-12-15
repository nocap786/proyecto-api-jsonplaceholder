"""Solicitudes HTTP del recurso comments."""

from auxiliares.urls import URL_COMMENTS
from negocio.respuestas import enviar


def listar_comments():
    return enviar("GET", URL_COMMENTS)


def buscar_comments(id_registro):
    return enviar("GET", f"{URL_COMMENTS}/{id_registro}")


def crear_comments(datos):
    return enviar("POST", URL_COMMENTS, datos)


def modificar_comments(id_registro, datos):
    return enviar("PUT", f"{URL_COMMENTS}/{id_registro}", {"id": id_registro, **datos})


def eliminar_comments(id_registro):
    return enviar("DELETE", f"{URL_COMMENTS}/{id_registro}")
