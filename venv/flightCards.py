import flet as ft
from typing import Optional
from flightsModified import FlightCardInfo

def FlightCard(flight: FlightCardInfo, label_content: Optional[str] = None, label_color=ft.Colors.RED_600, on_select = None):
    right_panel_ref = ft.Ref[ft.Container]()
    
    # Hover function
    def on_hover(e):
        if e.data == "true":
            right_panel_ref.current.bgcolor = ft.Colors.GREY_300
        else:
            right_panel_ref.current.bgcolor = ft.Colors.WHITE
        right_panel_ref.current.update()


    # Left panel
    left_panel = ft.Container(
        expand=3,
        padding=ft.padding.only(left=20, right=20, top=0, bottom=10),
        content=ft.Column(
            [
                # Label Row
                ft.Row(
                    [
                        ft.Container(
                            content=ft.Text(label_content, size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
                            if label_content else None,
                            padding=ft.padding.only(left=8, right=8, top=4, bottom=4),
                            bgcolor=label_color,
                            border_radius=ft.border_radius.all(5),
                            margin=ft.margin.only(right=10),
                        ) if label_content else ft.Container(width=0, height=0),

                        ft.Container(
                            content=ft.Text(flight.scales, size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE54),
                            padding=ft.padding.only(left=8, right=8, top=4, bottom=4),
                            border=ft.border.all(1, ft.Colors.WHITE54),
                            border_radius=ft.border_radius.all(5),
                        ),
                    ],
                    height=30,
                    alignment=ft.MainAxisAlignment.START,
                ),

                # Airline Info and Duration
                ft.Row(
                    [
                        ft.Text(f"AeroIbero {flight.flight_number}", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                        ft.Container(expand=True),
                        ft.Text(flight.duration, size=14, color=ft.Colors.WHITE54),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),

                # Time and Route
                ft.Row(
                    [
                        ft.Text(flight.departure_time, size=32, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE),
                        ft.Container(
                            expand=True,
                            content=ft.Row(
                                [
                                    ft.Container(width=10, height=1, bgcolor=ft.Colors.WHITE, margin=ft.margin.only(right=5)),
                                    ft.Icon(ft.Icons.AIRPLANE_TICKET_ROUNDED, size=20, color=ft.Colors.WHITE54),
                                    ft.Container(expand=True, height=1, bgcolor=ft.Colors.WHITE54, margin=ft.margin.only(left=5)),
                                ],
                                spacing=0,
                                alignment=ft.MainAxisAlignment.CENTER,
                            ),
                        ),
                        ft.Text(flight.arrival_time, size=32, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.END,
                    spacing=10,
                ),

                # Airport Codes and Nonstop text
                ft.Row(
                    [
                        ft.Text(flight.origin, size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE70),
                        ft.Container(expand=True),
                        #ft.Text("NonStop", size=12, color=ft.Colors.WHITE54),
                        ft.Text(flight.scales, size=12, color=ft.Colors.WHITE54),
                        ft.Container(expand=True),
                        ft.Text(flight.destination, size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE70),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),

                ft.Divider(height=10, color=ft.Colors.WHITE10),

                # Bottom links
                ft.Row(
                    [
                        ft.Text("Details", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_ACCENT_400),
                        ft.Container(width=10),
                        ft.Text("Seats", size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_ACCENT_400),
                        ft.Container(expand=True),
                        ft.Icon(ft.Icons.WIFI_ROUNDED, size=20, color=ft.Colors.WHITE54),
                        ft.Icon(ft.Icons.POWER, size=20, color=ft.Colors.WHITE54),
                        ft.Icon(ft.Icons.USB_ROUNDED, size=20, color=ft.Colors.WHITE54),
                        ft.Icon(ft.Icons.DESKTOP_MAC_OUTLINED, size=20, color=ft.Colors.WHITE54),
                    ],
                    alignment=ft.MainAxisAlignment.START,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ],
            spacing=8,
        ),
    )

    # Right panel
    right_panel = ft.Container(
        ref=right_panel_ref,
        content=ft.Column(
            [
                ft.Text("AeroIbero Main", size=14, color=ft.Colors.BLACK),
                ft.Container(expand=True),
                ft.Text(f"{flight.finalCost}", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                ft.Text("One-way", size=12, color=ft.Colors.BLACK54),
                ft.Container(height=20),
                ft.Container(
                    content=ft.Text("SELECT", weight=ft.FontWeight.BOLD),
                    bgcolor=ft.Colors.RED_600,
                    padding=ft.padding.all(10),
                    border_radius=5,
                    alignment=ft.alignment.center,
                    on_click=lambda e: on_select(flight) if on_select else None,
                    ink=True,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width=200,
        padding=ft.padding.all(10),
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.border_radius.only(top_right=15, bottom_right=15),
    )

    # Main card container
    return ft.Container(
        content=ft.Row(
            [
                left_panel,
                ft.Container(width=1, bgcolor=ft.Colors.BLACK12),
                right_panel,
            ],
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        width=800,
        height=210,
        bgcolor=ft.Colors.BLUE_GREY_900,
        border_radius=ft.border_radius.all(15),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=10,
            color=ft.Colors.with_opacity(0.4, ft.Colors.BLACK),
            offset=ft.Offset(0, 0),
        ),
        margin=ft.margin.only(bottom=20),
        on_hover=on_hover,
    )

def flightCardsContainer(page: ft.Page, availableFlights: list):
    # Build FlightCard list dynamically
    flight_cards = [
        FlightCard(
            f["flight"],
            label_content=f["label"],
            label_color=f["color"]
        )
        for f in availableFlights
    ]

    return ft.Container(
        content=ft.Column(
            [
                ft.Text("Flights Available", size=30, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                *flight_cards,  # unpack the list of cards
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.ADAPTIVE,
        ),
        padding=20,
    )
