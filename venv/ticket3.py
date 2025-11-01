import flet as ft
from flightsModified import *

# Assuming you have "from flightsModified import *" here

# Function to generate Tickers per passenger and flight
def generateTickets(booking: Booking) -> list[ft.Container]:
    tickets = []
    for passenger in booking.passengers:
        for flight in booking.itinerary.flights:
            # *** CHANGE IS HERE: Call the new function FlightTicket3 ***
            ticket = FlightTicket3(passenger, flight)
            tickets.append(ticket)
    return tickets

# Helper function for Ticket 3: Creates a label/value column for the white card
def create_ticket_field(label: str, value: str, label_size=10, value_size=14, value_weight=ft.FontWeight.BOLD):
    return ft.Column(
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.START,
        controls=[
            ft.Text(label.upper(), size=label_size, color=ft.Colors.BLUE_GREY_400),
            ft.Text(value, size=value_size, weight=value_weight, color=ft.Colors.BLACK87),
        ]
    )

# The new function that generates the Ticket 3 UI
def FlightTicket3(passenger: Passenger, flight: Flight) -> ft.Container:
    
    # Calculate travel time in 'Xh Ym' format
    total_seconds = flight.duration.total_seconds()
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    travel_time_str = f"{hours}h {minutes}m"
    
    # Format costs
    cost_str = f"${flight.cost:,.2f}"
    total_cost_str = f"${flight.total_flight_cost():,.2f}"

    # --- Header: Flight Route and Times ---
    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            # Origin Code (Large)
            ft.Text(
                flight.origin.split(" ")[0].upper()[:3] if " " in flight.origin else flight.origin.upper()[:3],
                size=40, weight=ft.FontWeight.W_900, color=ft.Colors.DEEP_PURPLE
            ),
            # Route Info
            ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=2,
                controls=[
                    ft.Text(f"{flight.departure_time.strftime('%H:%M')} → {flight.arrival_time.strftime('%H:%M')}", 
                            size=14, color=ft.Colors.BLACK54),
                    ft.Icon(ft.Icons.FLIGHT, size=24, color=ft.Colors.DEEP_PURPLE_ACCENT_100),
                    ft.Text(travel_time_str, size=12, color=ft.Colors.BLACK45),
                ]
            ),
            # Destination Code (Large)
            ft.Text(
                flight.destination.split(" ")[0].upper()[:3] if " " in flight.destination else flight.destination.upper()[:3],
                size=40, weight=ft.FontWeight.W_900, color=ft.Colors.DEEP_PURPLE
            ),
        ]
    )

    # --- Flight Details Row 1 ---
    details_row_1 = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            create_ticket_field("Flight No.", flight.flight_number),
            create_ticket_field("Date", flight.departure_time.strftime("%d %b %Y")),
            create_ticket_field("Gate/Door", f"{flight.gate}/{flight.door}"),
            create_ticket_field("Type", flight.flight_type.upper()),
        ]
    )

    # --- Passenger Details Row ---
    passenger_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            create_ticket_field("Passenger", f"{passenger.first_name} {passenger.last_name}".upper(), value_size=16, value_weight=ft.FontWeight.W_600),
            create_ticket_field("Client No.", str(passenger.client_number), value_size=12),
            create_ticket_field("Nationality", passenger.nationality.upper(), value_size=12),
        ]
    )
    
    # --- Cost/Financial Details Row ---
    cost_row = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            create_ticket_field("Base Cost", cost_str, value_size=12),
            create_ticket_field("Taxes/Fees", f"${flight.taxes + flight.airport_fee:,.2f}", value_size=12),
            create_ticket_field("Discount", f"-${flight.discount:,.2f}", value_size=12, value_weight=ft.FontWeight.NORMAL),
            create_ticket_field("TOTAL COST", total_cost_str, value_size=16, value_weight=ft.FontWeight.W_900),
        ]
    )

    # --- Main Container for the Ticket ---
    return ft.Container(
        width=700,
        padding=ft.padding.all(20),
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.border_radius.all(12),
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.BLACK12),
        content=ft.Column(
            spacing=18,
            controls=[
                header,
                ft.Divider(height=1, color=ft.Colors.BLUE_GREY_100, thickness=1),
                details_row_1,
                ft.Divider(height=1, color=ft.Colors.BLUE_GREY_100, thickness=1),
                passenger_row,
                ft.Divider(height=1, color=ft.Colors.BLUE_GREY_100, thickness=1),
                cost_row,
            ]
        )
    )