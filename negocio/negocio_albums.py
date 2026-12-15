"""Solicitudes HTTP del recurso albums."""

from auxiliares.urls import URL_ALBUMS
from negocio.respuestas import enviar


def listar_albums():
    return enviar("GET", URL_ALBUMS)


def buscar_albums(id_registro):
    return enviar("GET", f"{URL_ALBUMS}/{id_registro}")


def crear_albums(datos):
    return enviar("POST", URL_ALBUMS, datos)


def modificar_albums(id_registro, datos):
    return enviar("PUT", f"{URL_ALBUMS}/{id_registro}", {"id": id_registro, **datos})


def eliminar_albums(id_registro):
    return enviar("DELETE", f"{URL_ALBUMS}/{id_registro}")
