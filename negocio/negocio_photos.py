"""Solicitudes HTTP del recurso photos."""

from auxiliares.urls import URL_PHOTOS
from negocio.respuestas import enviar


def listar_photos():
    return enviar("GET", URL_PHOTOS)


def buscar_photos(id_registro):
    return enviar("GET", f"{URL_PHOTOS}/{id_registro}")


def crear_photos(datos):
    return enviar("POST", URL_PHOTOS, datos)


def modificar_photos(id_registro, datos):
    return enviar("PUT", f"{URL_PHOTOS}/{id_registro}", {"id": id_registro, **datos})


def eliminar_photos(id_registro):
    return enviar("DELETE", f"{URL_PHOTOS}/{id_registro}")
