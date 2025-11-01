import flet as ft

def NavLink(text: str, bold: bool = False) -> ft.Text:
    return ft.Text(
        text.upper(),
        size=14,
        weight=ft.FontWeight.BOLD if bold else ft.FontWeight.W_500,
        color=ft.Colors.WHITE,
        
        tooltip=f"Go to {text} page",
    )

def Logo() -> ft.Row:
    """Creates the stylized logo structure."""
    return ft.Row(
        [
            ft.Icon(ft.Icons.FLIGHT, color=ft.Colors.WHITE, size=24), 
            ft.Text(
                "AEROIBERO", 
                size=20, 
                weight=ft.FontWeight.BOLD, 
                color=ft.Colors.RED_600
            ),
        ],
        spacing=4
    )

def AuthButton(text: str, is_primary: bool = False) -> ft.Control:
    """Creates the Sign Up or Log In button style."""
    if is_primary:
        # LOG IN button
        return ft.Container(
            content=ft.Text(
                text.upper(), 
                weight=ft.FontWeight.BOLD, 
                color=ft.Colors.WHITE, 
                size=14
            ),
            
            bgcolor=ft.Colors.RED_700, 
            padding=ft.padding.only(left=16, right=16, top=8, bottom=8),
            border_radius=5,
            
            on_click=lambda e: print(f"{text} clicked"),
            ink=True
        )
    else:
        # SIGN UP link 
        return ft.TextButton(
            content=ft.Text(
                text.upper(), 
                color=ft.Colors.WHITE,
                size=14, 
                weight=ft.FontWeight.BOLD
            ),
            on_click=lambda e: print(f"{text} clicked"),
        )