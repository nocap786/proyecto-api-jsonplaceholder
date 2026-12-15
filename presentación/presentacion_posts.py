from auxiliares.opciones_menu import MENU_POSTS
from negocio import negocio_posts
from presentación.entradas import (
    confirmar,
    ejecutar_menu,
    mostrar_lista,
    mostrar_resultado,
    pausar,
    pedir_campo,
    pedir_id,
)


def _pedir_datos():
    return {
        "userId": pedir_id("ID del usuario: "),
        "title": pedir_campo("Título: "),
        "body": pedir_campo("Contenido: "),
    }


def _consultar():
    ok, mensaje, registros = negocio_posts.listar_posts()
    if ok:
        mostrar_lista("POSTS", registros, "posts")
    print(mensaje)
    pausar()


def _buscar():
    id_registro = pedir_id("ID de la publicación: ")
    mostrar_resultado(negocio_posts.buscar_posts(id_registro))


def _crear():
    mostrar_resultado(negocio_posts.crear_posts(_pedir_datos()))


def _modificar():
    id_registro = pedir_id("ID de la publicación: ")
    mostrar_resultado(negocio_posts.modificar_posts(id_registro, _pedir_datos()))


def _eliminar():
    id_registro = pedir_id("ID de la publicación: ")
    if confirmar("¿Confirmar eliminacion?"):
        mostrar_resultado(negocio_posts.eliminar_posts(id_registro))


def menu_posts():
    ejecutar_menu(
        "GESTION DE POSTS",
        MENU_POSTS,
        [_consultar, _buscar, _crear, _modificar, _eliminar],
    )
