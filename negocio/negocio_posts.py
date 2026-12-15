"""Solicitudes HTTP del recurso posts."""

from auxiliares.urls import URL_POSTS
from negocio.respuestas import enviar


def listar_posts():
    return enviar("GET", URL_POSTS)


def buscar_posts(id_registro):
    return enviar("GET", f"{URL_POSTS}/{id_registro}")


def crear_posts(datos):
    return enviar("POST", URL_POSTS, datos)


def modificar_posts(id_registro, datos):
    return enviar("PUT", f"{URL_POSTS}/{id_registro}", {"id": id_registro, **datos})


def eliminar_posts(id_registro):
    return enviar("DELETE", f"{URL_POSTS}/{id_registro}")
