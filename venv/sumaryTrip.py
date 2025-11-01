import flet as ft

# --- Data Class ---

class Flight:
    """
    A simple data class to hold flight information.
    We include duration and date to match the visual information in the image.
    """
    def __init__(self, flight_number: str, origin: str, destination: str, departure_time: str, arrival_time: str, duration: str, date: str, cost: float, taxes: float):
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.duration = duration
        self.date = date
        self.cost = cost
        self.taxes = taxes

# --- Custom Flet Component (Function) ---

def create_flight_card(flight: Flight, line_color: str) -> ft.Container:
    """
    Builds and returns the flight details UI as a single ft.Container control.
    This replaces the ft.UserControl class structure.
    """

    # The main layout consists of the colored accent bar and the main content column
    main_row = ft.Row(
        [
            # 1. Left Accent Line
            ft.Container(
                width=6,
                height=100,
                bgcolor=line_color,
                # Rounded corners only on the left side
                border_radius=ft.BorderRadius(top_left=5, bottom_left=5, top_right=0, bottom_right=0),
            ),

            # 2. Flight Details Content Area
            ft.Container(
                expand=True,
                padding=ft.padding.only(left=15, right=10, top=10, bottom=10),
                content=ft.Column(
                    [
                        # --- Top Row (One Way, Flight No, Nonstop, Icon) ---
                        ft.Row(
                            [
                                # Left Group: One Way / Change Flight
                                ft.Column(
                                    [
                                        ft.Text("One Way", weight=ft.FontWeight.W_700, color=ft.Colors.BLUE_900, size=14),
                                        ft.Text("Change Flight", color=ft.Colors.BLUE_700, size=10),
                                    ],
                                    spacing=2,
                                ),
                                
                                # Center: Flight Number
                                ft.Text(flight.flight_number, size=11, color=ft.Colors.BLACK54),

                                ft.Container(expand=True), # Pushes the next elements to the right

                                # Right Group: Nonstop duration and arrow icon
                                ft.Column(
                                    [
                                        ft.Text(f"Nonstop, {flight.duration}", size=11, color=ft.Colors.BLACK54, text_align=ft.TextAlign.RIGHT),
                                        ft.Container(height=1), # Spacer for vertical alignment
                                    ],
                                    horizontal_alignment=ft.CrossAxisAlignment.END,
                                    spacing=0
                                ),
                                ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, color=ft.Colors.RED_700, size=18)
                            ],
                            alignment=ft.MainAxisAlignment.START,
                            vertical_alignment=ft.CrossAxisAlignment.START
                        ),
                        
                        # A small separator space between the two main rows
                        ft.Container(height=8),
                        
                        # --- Middle/Main Row (Route, Date, Times/Comfort Extra) ---
                        ft.Row(
                            [
                                # Route (Origin -> Destination)
                                ft.Text(
                                    f"{flight.origin} \u25B6 {flight.destination}", # \u25B6 is the play/triangle symbol
                                    weight=ft.FontWeight.W_700,
                                    size=18,
                                    color=ft.Colors.BLACK87
                                ),
                                
                                ft.VerticalDivider(width=30, color=ft.Colors.TRANSPARENT), # Visual spacing

                                # Date
                                ft.Text(flight.date, size=16, weight=ft.FontWeight.W_500),
                                
                                ft.Container(expand=True), # Pushes times to the far right

                                # Times and "Comfort Extra" (aligned right)
                                ft.Column(
                                    [
                                        ft.Text(
                                            f"{flight.departure_time} - {flight.arrival_time}",
                                            size=16,
                                            weight=ft.FontWeight.W_500,
                                            text_align=ft.TextAlign.RIGHT
                                        ),
                                        ft.Text("Comfort Extra", size=11, color=ft.Colors.BLACK54, text_align=ft.TextAlign.RIGHT),
                                    ],
                                    spacing=2,
                                    horizontal_alignment=ft.CrossAxisAlignment.END
                                )
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.START
                        )
                    ],
                    spacing=0 # Minimal spacing for the main column to keep content tight
                )
            )
        ],
        vertical_alignment=ft.CrossAxisAlignment.START,
        spacing=0, # No spacing between the bar and the content
    )

    # Apply card-level styling (shadow, background, full border radius)
    return ft.Container(
        content=main_row,
        width=600, # Fixed width for demonstration clarity
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.border_radius.all(8),
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=5,
            color=ft.Colors.BLACK38,
            offset=ft.Offset(0, 3),
        ),
    )

# --- Flet App Demonstration ---

def main(page: ft.Page):
    page.title = "Flet Flight Card Demo"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 20
    page.bgcolor = ft.Colors.BLUE_GREY_100
    page.update()

    # 1. Define the demo flight data (including mocked date/duration for display)
    demo_flight = Flight(
        flight_number="DL624", 
        origin="MEX", 
        destination="JFK", 
        departure_time="2:30pm", 
        arrival_time="9:34pm",
        duration="5h 4m", # Added for visual accuracy
        date="Fri, Oct 24", # Added for visual accuracy
        cost=266.00,
        taxes=129.19
    )

    # 2. Create the FlightCard instance with the blue accent line
    card1 = create_flight_card(
        flight=demo_flight, 
        line_color=ft.Colors.BLUE_700  # The color of the left accent line
    )
    
    # 3. Create a second card to show color customization
    demo_flight_2 = Flight(
        flight_number="AA100", 
        origin="LHR", 
        destination="LAX", 
        departure_time="10:00am", 
        arrival_time="1:55pm",
        duration="10h 55m",
        date="Sat, Oct 25",
        cost=850.50,
        taxes=150.00
    )

    card2 = create_flight_card(
        flight=demo_flight_2,
        line_color=ft.Colors.AMBER_600
    )


    page.add(
        ft.Text("Flight Search Results", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_900),
        ft.Container(height=20),
        card1,
        ft.Container(height=10),
        card2,
    )

if __name__ == "__main__":
    ft.app(target=main)
