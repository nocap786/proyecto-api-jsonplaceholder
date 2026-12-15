"""Utilidades de entrada y salida por consola (solo interaccion con el usuario)."""

from auxiliares.info_app import (
    MSG_CAMPO_OBLIGATORIO,
    MSG_CORREO_INVALIDO,
    MSG_ENTERO_INVALIDO,
    MSG_OPCION_INVALIDA,
    MSG_SI_NO,
    MSG_SIN_REGISTROS,
    MSG_URL_INVALIDA,
)
from auxiliares.validaciones import correo_valido, texto_valido, url_valida

ANCHO = 40


def mostrar_menu(titulo, opciones):
    print("\n" + "=" * ANCHO)
    print(titulo.center(ANCHO))
    print("=" * ANCHO)
    for numero, texto in enumerate(opciones, start=1):
        print(f"{numero}. {texto}")
    print("=" * ANCHO)
    return input("Seleccione una opcion: ").strip()


def ejecutar_menu(titulo, opciones, acciones):
    """Muestra el menu en bucle. La ultima opcion siempre es 'volver'."""
    while True:
        opcion = mostrar_menu(titulo, opciones)
        if opcion == str(len(opciones)):
            return
        if opcion.isdigit() and 1 <= int(opcion) <= len(acciones):
            acciones[int(opcion) - 1]()
        else:
            print(MSG_OPCION_INVALIDA)


def pedir_texto(mensaje, obligatorio=True):
    while True:
        valor = input(mensaje).strip()
        if valor or not obligatorio:
            return valor
        print(MSG_CAMPO_OBLIGATORIO)


def pedir_entero(mensaje, minimo=None):
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print(MSG_ENTERO_INVALIDO)
            continue
        if minimo is not None and valor < minimo:
            print(f"El valor debe ser mayor o igual a {minimo}.")
            continue
        return valor


def pedir_id(mensaje):
    return pedir_entero(mensaje, minimo=1)


def _pedir_validado(mensaje, es_valido, error):
    while True:
        valor = pedir_texto(mensaje)
        if es_valido(valor):
            return valor
        print(error)


def pedir_campo(mensaje):
    return _pedir_validado(mensaje, texto_valido, "Texto demasiado largo (maximo 500).")


def pedir_correo(mensaje):
    return _pedir_validado(mensaje, correo_valido, MSG_CORREO_INVALIDO)


def pedir_url(mensaje):
    return _pedir_validado(mensaje, url_valida, MSG_URL_INVALIDA)


def pedir_si_no(mensaje):
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print(MSG_SI_NO)


def confirmar(mensaje):
    return input(f"{mensaje} (s/n): ").strip().lower() == "s"


def pausar():
    input("\nPresione Enter para continuar...")


def mostrar_registro(registro, prefijo=""):
    """Muestra cada campo. Los objetos anidados (users) se muestran con sangria."""
    for campo, valor in registro.items():
        if isinstance(valor, dict):
            print(f"{prefijo}{campo}:")
            mostrar_registro(valor, prefijo + "    ")
        else:
            print(f"{prefijo}{campo}: {str(valor).replace(chr(10), ' ')}")


def mostrar_lista(titulo, registros, nombre_plural):
    print(f"\n========== {titulo} ==========")
    if not registros:
        print(MSG_SIN_REGISTROS.format(nombre_plural))
    for registro in registros:
        mostrar_registro(registro)
        print("-" * ANCHO)
    print(f"Total: {len(registros)}")


def mostrar_resultado(resultado):
    """Imprime el mensaje y el contenido de un resultado (ok, mensaje, contenido)."""
    ok, mensaje, contenido = resultado
    print(f"\n{mensaje}")
    if ok and contenido:
        mostrar_registro(contenido)
    pausar()
