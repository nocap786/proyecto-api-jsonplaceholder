from auxiliares.opciones_menu import MENU_PHOTOS
from negocio import negocio_photos
from presentación.entradas import (
    confirmar,
    ejecutar_menu,
    mostrar_lista,
    mostrar_resultado,
    pausar,
    pedir_campo,
    pedir_id,
    pedir_url,
)


def _pedir_datos():
    return {
        "albumId": pedir_id("ID del álbum: "),
        "title": pedir_campo("Título: "),
        "url": pedir_url("URL de la foto: "),
        "thumbnailUrl": pedir_url("URL de la miniatura: "),
    }


def _consultar():
    ok, mensaje, registros = negocio_photos.listar_photos()
    if ok:
        mostrar_lista("PHOTOS", registros, "photos")
    print(mensaje)
    pausar()


def _buscar():
    id_registro = pedir_id("ID de la foto: ")
    mostrar_resultado(negocio_photos.buscar_photos(id_registro))


def _crear():
    mostrar_resultado(negocio_photos.crear_photos(_pedir_datos()))


def _modificar():
    id_registro = pedir_id("ID de la foto: ")
    mostrar_resultado(negocio_photos.modificar_photos(id_registro, _pedir_datos()))


def _eliminar():
    id_registro = pedir_id("ID de la foto: ")
    if confirmar("¿Confirmar eliminacion?"):
        mostrar_resultado(negocio_photos.eliminar_photos(id_registro))


def menu_photos():
    ejecutar_menu(
        "GESTION DE PHOTOS",
        MENU_PHOTOS,
        [_consultar, _buscar, _crear, _modificar, _eliminar],
    )
