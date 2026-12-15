from auxiliares.opciones_menu import MENU_USERS
from negocio import negocio_users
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
        "name": pedir_campo("Nombre: "),
        "username": pedir_campo("Nombre de usuario: "),
        "email": pedir_correo("Correo: "),
        "address": {
            "street": pedir_campo("Calle: "),
            "suite": pedir_campo("Departamento o casa: "),
            "city": pedir_campo("Ciudad: "),
            "zipcode": pedir_campo("Codigo postal: "),
            "geo": {
                "lat": pedir_campo("Latitud: "),
                "lng": pedir_campo("Longitud: "),
            },
        },
        "phone": pedir_campo("Telefono: "),
        "website": pedir_campo("Sitio web: "),
        "company": {
            "name": pedir_campo("Nombre de la empresa: "),
            "catchPhrase": pedir_campo("Eslogan de la empresa: "),
            "bs": pedir_campo("Rubro de la empresa: "),
        },
    }


def _consultar():
    ok, mensaje, registros = negocio_users.listar_users()
    if ok:
        mostrar_lista("USERS", registros, "users")
    print(mensaje)
    pausar()


def _buscar():
    id_registro = pedir_id("ID del usuario: ")
    mostrar_resultado(negocio_users.buscar_users(id_registro))


def _crear():
    mostrar_resultado(negocio_users.crear_users(_pedir_datos()))


def _modificar():
    id_registro = pedir_id("ID del usuario: ")
    mostrar_resultado(negocio_users.modificar_users(id_registro, _pedir_datos()))


def _eliminar():
    id_registro = pedir_id("ID del usuario: ")
    if confirmar("¿Confirmar eliminacion?"):
        mostrar_resultado(negocio_users.eliminar_users(id_registro))


def menu_users():
    ejecutar_menu(
        "GESTION DE USERS",
        MENU_USERS,
        [_consultar, _buscar, _crear, _modificar, _eliminar],
    )
