from auxiliares.info_app import (
    MSG_DESPEDIDA,
    MSG_ERROR_INESPERADO,
    MSG_SESION_INTERRUMPIDA,
)
from presentación.menu_api import menu_principal


def main():
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print(f"\n{MSG_SESION_INTERRUMPIDA}")
    except Exception as error:
        print(MSG_ERROR_INESPERADO.format(error))

    print(MSG_DESPEDIDA)


if __name__ == "__main__":
    main()
