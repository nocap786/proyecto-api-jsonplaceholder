"""Solicitudes HTTP del recurso users."""

from auxiliares.urls import URL_USERS
from negocio.respuestas import enviar


def listar_users():
    return enviar("GET", URL_USERS)


def buscar_users(id_registro):
    return enviar("GET", f"{URL_USERS}/{id_registro}")


def crear_users(datos):
    return enviar("POST", URL_USERS, datos)


def modificar_users(id_registro, datos):
    return enviar("PUT", f"{URL_USERS}/{id_registro}", {"id": id_registro, **datos})


def eliminar_users(id_registro):
    return enviar("DELETE", f"{URL_USERS}/{id_registro}")
