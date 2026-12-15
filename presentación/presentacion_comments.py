from auxiliares.opciones_menu import MENU_COMMENTS
from negocio import negocio_comments
from presentación.entradas import (
    confirmar,
    ejecutar_menu,
    mostrar_lista,
    mostrar_resultado,
    pausar,
    pedir_campo,
    pedir_correo,
    pedir_id,
)


def _pedir_datos():
    return {
        "postId": pedir_id("ID de la publicación: "),
        "name": pedir_campo("Nombre: "),
        "email": pedir_correo("Correo: "),
        "body": pedir_campo("Comentario: "),
    }


def _consultar():
    ok, mensaje, registros = negocio_comments.listar_comments()
    if ok:
        mostrar_lista("COMMENTS", registros, "comments")
    print(mensaje)
    pausar()


def _buscar():
    id_registro = pedir_id("ID del comentario: ")
    mostrar_resultado(negocio_comments.buscar_comments(id_registro))


def _crear():
    mostrar_resultado(negocio_comments.crear_comments(_pedir_datos()))


def _modificar():
    id_registro = pedir_id("ID del comentario: ")
    mostrar_resultado(negocio_comments.modificar_comments(id_registro, _pedir_datos()))


def _eliminar():
    id_registro = pedir_id("ID del comentario: ")
    if confirmar("¿Confirmar eliminacion?"):
        mostrar_resultado(negocio_comments.eliminar_comments(id_registro))


def menu_comments():
    ejecutar_menu(
        "GESTION DE COMMENTS",
        MENU_COMMENTS,
        [_consultar, _buscar, _crear, _modificar, _eliminar],
    )
