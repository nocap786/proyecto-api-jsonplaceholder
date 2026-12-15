from auxiliares.opciones_menu import MENU_TODOS
from negocio import negocio_todos
from presentación.entradas import (
    confirmar,
    ejecutar_menu,
    mostrar_lista,
    mostrar_resultado,
    pausar,
    pedir_campo,
    pedir_id,
    pedir_si_no,
)


def _pedir_datos():
    return {
        "userId": pedir_id("ID del usuario: "),
        "title": pedir_campo("Título: "),
        "completed": pedir_si_no("¿Completada?"),
    }


def _consultar():
    ok, mensaje, registros = negocio_todos.listar_todos()
    if ok:
        mostrar_lista("TODOS", registros, "todos")
    print(mensaje)
    pausar()


def _buscar():
    id_registro = pedir_id("ID de la tarea: ")
    mostrar_resultado(negocio_todos.buscar_todos(id_registro))


def _crear():
    mostrar_resultado(negocio_todos.crear_todos(_pedir_datos()))


def _modificar():
    id_registro = pedir_id("ID de la tarea: ")
    mostrar_resultado(negocio_todos.modificar_todos(id_registro, _pedir_datos()))


def _eliminar():
    id_registro = pedir_id("ID de la tarea: ")
    if confirmar("¿Confirmar eliminacion?"):
        mostrar_resultado(negocio_todos.eliminar_todos(id_registro))


def menu_todos():
    ejecutar_menu(
        "GESTION DE TODOS",
        MENU_TODOS,
        [_consultar, _buscar, _crear, _modificar, _eliminar],
    )
