import flet as ft
from flightsModified import *


# Function to generate Tickers per passenger and flight
def generateTickets(booking: Booking) -> list[ft.Container]:
    tickets=[]
    for passenger in booking.passengers:
        for flight in booking.itinerary.flights:
            ticket = FlightTicket(passenger, flight)
            tickets.append(ticket)
    return tickets

# Function to 
def FlightTicket(passenger: Passenger, flight: Flight) -> ft.Container:
    # Assuming 'ft' (flet) is imported, and 'flight' and 'passenger' objects are available.
        # Create the small labels at the bottom
    def create_detail_column(label: str, value: str):
        return ft.Column(
            [
                ft.Text(label, size=11.5, color=ft.Colors.WHITE54),
                ft.Text(value, size=14.5, weight=ft.FontWeight.W_400, color=ft.Colors.WHITE),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.START,
            spacing=0
        )

    # Calculate travel time in 'Xh Ym' format
    total_seconds = flight.duration.total_seconds()
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    travel_time_str = f"{hours}h {minutes}m"

    # Left section: QR code
    qr_section = ft.Container(
        content=ft.Column(
            [
                # QR Code Placeholder
                ft.Container(
                    width=140,
                    height=140,
                    content=ft.Text("QR CODE", color=ft.Colors.BLACK, size=18),
                    alignment=ft.alignment.center,
                    bgcolor=ft.Colors.WHITE,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        ),
        padding=20,
        bgcolor=ft.Colors.GREY_900,
        border_radius=ft.border_radius.only(top_left=15, bottom_left=15),
        width=175,
        alignment=ft.alignment.center,
        height=230
    )

    # Dot line separator
    dot_line = ft.Container(
        ft.Column(
            controls=[
                ft.Text("•", size=10, color="white") for _ in range(20)
            ],
            spacing=-5,
            alignment=ft.MainAxisAlignment.CENTER
        ),
        bgcolor=ft.Colors.GREY_900,
        height=220,
    )

    # Right Section: Flight Details
    details_section = ft.Container(
        content=ft.Column(
            [
                # --- Top Row: Codes, Stops, Duration ---
                ft.Row(
                    [
                        # Origin (using flight.origin for both IATA code and city name/placeholder)
                        ft.Column([
                            ft.Text(flight.origin, size=40, weight=ft.FontWeight.W_800, color=ft.Colors.WHITE),
                            ft.Text(flight.origin, size=12, color=ft.Colors.WHITE54),
                        ], horizontal_alignment=ft.CrossAxisAlignment.START, spacing=2),
                        
                        # Route Info (Center)
                        ft.Column([
                            # Stop Count - Hardcoded as "Direct" for simplicity
                            ft.Text("Direct", size=14, color=ft.Colors.WHITE54, text_align=ft.TextAlign.CENTER),
                            # Dotted Line
                            ft.Container(
                                content=ft.Text("-------------------------------------------------", color=ft.Colors.WHITE54, size=10),
                                padding=ft.padding.only(top=0)
                            ),
                            # Travel Time Pill
                            ft.Container(
                                content=ft.Text(travel_time_str, size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK),
                                bgcolor=ft.Colors.LIME_ACCENT_400,
                                padding=ft.padding.only(left=8, right=8, top=4, bottom=4),
                                border_radius=15,
                                margin=ft.margin.only(top=10),
                                alignment=ft.alignment.center
                            )
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=0),

                        # Destination (using flight.destination for both IATA code and city name/placeholder)
                        ft.Column([
                            ft.Text(flight.destination, size=40, weight=ft.FontWeight.W_800, color=ft.Colors.WHITE),
                            ft.Text(flight.destination, size=12, color=ft.Colors.WHITE54),
                        ], horizontal_alignment=ft.CrossAxisAlignment.END, spacing=2),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                ),
                
                ft.Container(height=4),

                # --- Row: Date, Departure Time, Arrival Time ---
                ft.Row(
                    [
                        create_detail_column("Date", flight.departure_time.strftime("%Y-%m-%d")),
                        create_detail_column("Departure", flight.departure_time.strftime("%H:%M")),
                        create_detail_column("Arrival", flight.arrival_time.strftime("%H:%M")),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    expand=True
                ),

                ft.Container(height=7), 

                # --- Row: Passenger, Gate/Seat, Terminal ---
                ft.Row(
                    [
                        create_detail_column("Passenger", f"{passenger.first_name} {passenger.last_name}"),
                        create_detail_column("Gate/Door", f"{flight.gate}/{flight.door}"),
                        create_detail_column("Terminal", "T1"), # Placeholder for Terminal
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    expand=True
                )
            ],
            spacing=5,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        ),
        padding=ft.padding.only(top=25, bottom=25, left=30, right=30),
        bgcolor=ft.Colors.GREY_900, 
        border_radius=ft.border_radius.only(top_right=15, bottom_right=15),
        height=230,
        width=540,
    )
    

    # Combine QR and details sections
    return ft.Container(
        content=ft.Row(
            [
                qr_section, 
                dot_line, 
                details_section
            ],
            spacing=0
        ),
        border_radius=ft.border_radius.all(15),
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.BLACK12)
    )
