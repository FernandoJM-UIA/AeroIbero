import flet as ft

def main(page: ft.Page):
    page.title = "Flet Boarding Pass"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20
    
    # Define a common style for the larger, primary text (like FCO, NAP)
    primary_text_style = ft.TextStyle(size=40, weight=ft.FontWeight.W_400, font_family="Arial")
    # Define a common style for the smaller labels (like ROMA, NAPOLI)
    label_style = ft.TextStyle(size=12, weight=ft.FontWeight.W_400, color=ft.Colors.BLACK54)
    # Define a common style for the feature text (like Gate C3, Seat 14B)
    feature_value_style = ft.TextStyle(size=18, weight=ft.FontWeight.W_400)
    # Define a common style for the feature labels (like TERMINAL, GATE)
    feature_label_style = ft.TextStyle(size=10, weight=ft.FontWeight.W_400, color=ft.Colors.BLACK54)

    # --- Header Row: Logo, Flight Number, Origin, Destination ---
    header_content = ft.Container(
        content=ft.Column(
            controls=[
                # Top Logo and Flight Number
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        # Alitalia Logo (Using Text for simplicity)
                        ft.Text("Alitalia", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                        # Flight Number
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                            spacing=0,
                            controls=[
                                ft.Text("FLIGHT", size=10, color=ft.Colors.BLACK54),
                                ft.Text("AL 101", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                            ],
                        ),
                    ],
                ),
                
                # Origin, Airplane Icon, Destination
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        # Origin (ROMA FCO)
                        ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("ROMA", style=label_style),
                                ft.Text("FCO", style=primary_text_style),
                            ],
                        ),
                        # Airplane Icon
                        ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, size=24, color=ft.Colors.BLUE_GREY_700),
                        # Destination (NAPOLI NAP)
                        ft.Column(
                            spacing=4,
                            horizontal_alignment=ft.CrossAxisAlignment.END,
                            controls=[
                                ft.Text("NAPOLI", style=label_style),
                                ft.Text("NAP", style=primary_text_style),
                            ],
                        ),
                    ],
                ),
            ],
        ),
        padding=ft.padding.only(left=20, right=20, top=15, bottom=15),
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.border_radius.only(top_left=10, top_right=10),
    )

    # --- Middle Section: Terminal/Gate/Seat/Class and Times/Duration ---
    middle_section = ft.Container(
        content=ft.Row(
            controls=[
                # Left Side: Terminal, Gate, Seat, Class
                ft.Container(
                    width=150,
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                        controls=[
                            # Terminal and Gate
                            ft.Row(
                                spacing=40,
                                controls=[
                                    # Terminal W
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text("TERMINAL", style=feature_label_style),
                                            ft.Text("W", style=feature_value_style, color=ft.Colors.GREEN_700),
                                        ]
                                    ),
                                    # Gate C3
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text("GATE", style=feature_label_style),
                                            ft.Text("C3", style=feature_value_style, color=ft.Colors.GREEN_700),
                                        ]
                                    ),
                                ],
                            ),
                            # Seat and Class
                            ft.Row(
                                spacing=45,
                                controls=[
                                    # Seat 14B
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text("SEAT", style=feature_label_style),
                                            ft.Text("14B", style=feature_value_style),
                                        ]
                                    ),
                                    # Class E
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text("CLASS", style=feature_label_style),
                                            ft.Text("E", style=feature_value_style),
                                        ]
                                    ),
                                ],
                            ),
                        ]
                    ),
                    padding=ft.padding.only(left=20, top=15, bottom=15),
                    # Light green divider
                    border_radius=ft.border_radius.all(0),
                    bgcolor=ft.Colors.LIGHT_GREEN_50,
                ),

                # Right Side: Boarding, Departure, Duration, Arrival
                ft.Container(
                    width=150,
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                        controls=[
                            # Boarding and Departure
                            ft.Row(
                                spacing=20,
                                controls=[
                                    # Boarding
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text("BOARDING", style=feature_label_style),
                                            ft.Text("11:05", style=feature_value_style),
                                        ]
                                    ),
                                    # Departure
                                    ft.Column(
                                        spacing=0,
                                        horizontal_alignment=ft.CrossAxisAlignment.END,
                                        controls=[
                                            ft.Text("DEPARTURE", style=feature_label_style),
                                            ft.Text("11:35", style=feature_value_style),
                                        ]
                                    ),
                                ],
                            ),
                            # Duration and Arrival
                            ft.Row(
                                spacing=30,
                                controls=[
                                    # Duration
                                    ft.Column(
                                        spacing=0,
                                        controls=[
                                            ft.Text("DURATION", style=feature_label_style),
                                            ft.Text("2:15", style=feature_value_style),
                                        ]
                                    ),
                                    # Arrival
                                    ft.Column(
                                        spacing=0,
                                        horizontal_alignment=ft.CrossAxisAlignment.END,
                                        controls=[
                                            ft.Text("ARRIVAL", style=feature_label_style),
                                            ft.Text("13:50", style=feature_value_style),
                                        ]
                                    ),
                                ],
                            ),
                        ]
                    ),
                    padding=ft.padding.only(right=20, top=15, bottom=15),
                    bgcolor=ft.Colors.WHITE,
                ),
            ],
            spacing=0,
        ),
        margin=ft.margin.only(top=-1), # Overlap slightly to ensure perfect line alignment
    )
    
    # --- Footer Section: Passenger, Date, QR Code ---
    footer_content = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                # Passenger and Date Info
                ft.Column(
                    spacing=10,
                    controls=[
                        # Passenger
                        ft.Column(
                            spacing=0,
                            controls=[
                                ft.Text("PASSENGER", style=feature_label_style),
                                ft.Text("UX DEPOT DOT COM", size=14, weight=ft.FontWeight.BOLD),
                            ]
                        ),
                        # Date
                        ft.Column(
                            spacing=0,
                            controls=[
                                ft.Text("DATE", style=feature_label_style),
                                ft.Text("MON, 1 JAN 2015", size=14, weight=ft.FontWeight.BOLD),
                            ]
                        ),
                    ],
                ),
                # QR Code Placeholder (Using a solid black square for a visual match)
                ft.Container(
                    width=60,
                    height=60,
                    bgcolor=ft.Colors.BLACK,
                    border_radius=4,
                ),
            ],
        ),
        padding=20,
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.border_radius.only(bottom_left=10, bottom_right=10),
    )


    # --- Main Boarding Pass Container ---
    boarding_pass = ft.Container(
        width=300, # Approximate width to match the visual scale
        border_radius=10,
        shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK26),
        content=ft.Column(
            spacing=0, # Crucial to eliminate space between sections
            controls=[
                header_content,
                middle_section,
                footer_content,
            ]
        )
    )

    page.add(boarding_pass)

if __name__ == "__main__":
    ft.app(target=main)