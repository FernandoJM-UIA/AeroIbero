import flet as ft
from navBar_components import NavLink, Logo, AuthButton

def build_navbar() -> ft.AppBar:
    """Creates the full navigation bar (AppBar)."""
    return ft.AppBar(
        bgcolor=ft.Colors.BLUE_GREY_900,
        toolbar_height=64,

        leading=ft.Container(content=Logo(), padding=ft.padding.only(left=50)),
        leading_width=160,

        title=ft.Row(
            controls=[
                ft.Container(width=40),
                NavLink("Book", bold=True),
                NavLink("Check-In", bold=True),
                NavLink("My Trips", bold=True),
                NavLink("Flight Status", bold=True),
                ft.Container(width=40),
                NavLink("Travel Info"),
                NavLink("SkyMiles"),
                NavLink("Need Help?"),
            ],
            spacing=20,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),

        actions=[
            AuthButton("Sign Up"),
            ft.Container(width=10),
            AuthButton("Log In", is_primary=True),
            ft.Container(
                content=ft.Stack([
                    ft.IconButton(
                        icon=ft.Icons.NOTIFICATIONS_OUTLINED,
                        icon_color=ft.Colors.WHITE,
                        icon_size=24,
                        on_click=lambda e: print("Notifications clicked"),
                        tooltip="Notifications"
                    ),
                    ft.Container(
                        width=8, height=8,
                        bgcolor=ft.Colors.RED,
                        border_radius=4,
                        top=8, right=8,
                    )
                ]),
                padding=ft.padding.only(right=10, left=10),
            ),
            ft.IconButton(
                icon=ft.Icons.SEARCH,
                icon_color=ft.Colors.WHITE,
                icon_size=26,
                on_click=lambda e: print("Search clicked"),
                tooltip="Search"
            ),
            ft.Container(width=10)
        ],
        center_title=False,
    )
