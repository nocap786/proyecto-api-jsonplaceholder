"""Solicitudes HTTP del recurso todos."""

from auxiliares.urls import URL_TODOS
from negocio.respuestas import enviar


def listar_todos():
    return enviar("GET", URL_TODOS)


def buscar_todos(id_registro):
    return enviar("GET", f"{URL_TODOS}/{id_registro}")


def crear_todos(datos):
    return enviar("POST", URL_TODOS, datos)


def modificar_todos(id_registro, datos):
    return enviar("PUT", f"{URL_TODOS}/{id_registro}", {"id": id_registro, **datos})


def eliminar_todos(id_registro):
    return enviar("DELETE", f"{URL_TODOS}/{id_registro}")
