from auxiliares.opciones_menu import MENU_ALBUMS
from negocio import negocio_albums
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
    }


def _consultar():
    ok, mensaje, registros = negocio_albums.listar_albums()
    if ok:
        mostrar_lista("ALBUMS", registros, "albums")
    print(mensaje)
    pausar()


def _buscar():
    id_registro = pedir_id("ID del álbum: ")
    mostrar_resultado(negocio_albums.buscar_albums(id_registro))


def _crear():
    mostrar_resultado(negocio_albums.crear_albums(_pedir_datos()))


def _modificar():
    id_registro = pedir_id("ID del álbum: ")
    mostrar_resultado(negocio_albums.modificar_albums(id_registro, _pedir_datos()))


def _eliminar():
    id_registro = pedir_id("ID del álbum: ")
    if confirmar("¿Confirmar eliminacion?"):
        mostrar_resultado(negocio_albums.eliminar_albums(id_registro))


def menu_albums():
    ejecutar_menu(
        "GESTION DE ALBUMS",
        MENU_ALBUMS,
        [_consultar, _buscar, _crear, _modificar, _eliminar],
    )
