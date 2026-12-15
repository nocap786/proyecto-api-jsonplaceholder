from auxiliares.info_app import APP_NOMBRE
from auxiliares.opciones_menu import MENU_PRINCIPAL
from presentación.entradas import ejecutar_menu
from presentación.presentacion_posts import menu_posts
from presentación.presentacion_comments import menu_comments
from presentación.presentacion_albums import menu_albums
from presentación.presentacion_photos import menu_photos
from presentación.presentacion_todos import menu_todos
from presentación.presentacion_users import menu_users


def menu_principal():
    print(f"\n{APP_NOMBRE}")
    ejecutar_menu(
        "MENU PRINCIPAL",
        MENU_PRINCIPAL,
        [
            menu_posts,
            menu_comments,
            menu_albums,
            menu_photos,
            menu_todos,
            menu_users,
        ],
    )
