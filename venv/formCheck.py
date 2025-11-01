import flet as ft
import re
from typing import Dict, Any, List
from datetime import date 
from flightsModified import FlightCardInfo, Passenger

def create_flight_card(flight: FlightCardInfo, line_color: str) -> ft.Container:
    """
    Builds and returns the flight details UI as a single ft.Container control.
    This replaces the ft.UserControl class structure.
    """

    # The main layout consists of the colored accent bar and the main content column
    main_row = ft.Row(
        [
            # 1. Left Accent Line
            ft.Container(
                width=8,
                height=100,
                bgcolor=line_color,
                # Rounded corners only on the left side
                border_radius=ft.BorderRadius(top_left=5, bottom_left=5, top_right=0, bottom_right=0),
            ),

            # 2. Flight Details Content Area
            ft.Container(
                expand=True,
                padding=ft.padding.only(left=30, right=30, top=10, bottom=10),
                content=ft.Column(
                    [
                        # --- Top Row (One Way, Flight No, Nonstop, Icon) ---
                        ft.Row(
                            [
                                # Left Group: One Way / Change Flight
                                ft.Column(
                                    [
                                        ft.Text("One Way", weight=ft.FontWeight.W_700, color=ft.Colors.WHITE, size=14),
                                        ft.Text("Change Flight", color=ft.Colors.WHITE70, size=10),
                                    ],
                                    spacing=2,
                                ),
                                
                                # Center: Flight Number
                                ft.Text(flight.flight_number, size=11, color=ft.Colors.WHITE60),

                                ft.Container(expand=True), # Pushes the next elements to the right

                                # Right Group: Nonstop duration and arrow icon
                                ft.Column(
                                    [
                                        ft.Text(f"{flight.scales}, {flight.duration}", size=11, color=ft.Colors.WHITE60, text_align=ft.TextAlign.RIGHT),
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
                        
                        
                        ft.Row(
                            [
                                # Route (Origin -> Destination)
                                ft.Text(
                                    f"{flight.origin} \u25B6 {flight.destination}", # triangle symbol
                                    weight=ft.FontWeight.W_700,
                                    size=18,
                                    color=ft.Colors.WHITE
                                ),
                                
                                ft.VerticalDivider(width=30, color=ft.Colors.TRANSPARENT), 

                                # Date
                                ft.Text(flight.date, size=16, weight=ft.FontWeight.W_500),
                                
                                ft.Container(expand=True), 

                                
                                ft.Column(
                                    [
                                        ft.Text(
                                            f"{flight.departure_time} - {flight.arrival_time}",
                                            size=16,
                                            weight=ft.FontWeight.W_500,
                                            text_align=ft.TextAlign.RIGHT
                                        ),
                                        ft.Text("VIP Class", size=11, color=ft.Colors.WHITE60, text_align=ft.TextAlign.RIGHT),
                                    ],
                                    spacing=2,
                                    horizontal_alignment=ft.CrossAxisAlignment.END
                                )
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.START
                        )
                    ],
                    spacing=0 
                )
            )
        ],
        vertical_alignment=ft.CrossAxisAlignment.START,
        spacing=0,
    )

    
    return ft.Container(
        content=main_row,
        width=800, 
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=ft.border_radius.all(8),
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=5,
            color=ft.Colors.BLACK38,
            offset=ft.Offset(0, 3),
        ),
    )

def ReusableFormInput(
    label: str, 
    placeholder: str, 
    is_required: bool, 
    input_type: str = "text", 
    options: List[str] = None, 
    on_change=None, 
    value: str = "", 
    value_ref: ft.Ref[ft.Control] = None,
    width: float | None = None,
) -> ft.Control:
    """
    Creates a flexible input control (TextField or Dropdown).
    """
    
    fill_color = ft.Colors.BLUE_GREY_900
    label_color = ft.Colors.WHITE70
    border_color = ft.Colors.BLUE_GREY_600
    
    required_text = "" if is_required else "optional"

    if input_type == "dropdown":
        control = ft.Dropdown(
            label=label,
            hint_text=placeholder + required_text,
            options=[ft.dropdown.Option(opt) for opt in options] if options else [],
            on_change=on_change,
            value=value if value else None,
            bgcolor=fill_color,
            label_style=ft.TextStyle(color=label_color),
            border_color=border_color,
            filled=True,
            content_padding=12,
            ref=value_ref,
            width=width
        )
    else: # option: Text or date
        keyboard_type = ft.KeyboardType.TEXT
        if "phone" in label.lower():
            keyboard_type = ft.KeyboardType.PHONE
        elif "email" in label.lower():
            keyboard_type = ft.KeyboardType.EMAIL
            
        control = ft.TextField(
            label=label,
            hint_text=placeholder + required_text,
            on_change=on_change,
            value=value,
            keyboard_type=keyboard_type,
            bgcolor=fill_color,
            label_style=ft.TextStyle(color=label_color),
            border_color=border_color,
            filled=True,
            content_padding=12,
            ref=value_ref
        )       
    return control

# Passenger
def PassengerFormScreen(page: ft.Page, selected_flight: FlightCardInfo, total_passengers: int, on_submit_callback = None, optionsNationality = None, optionsRace = None, searchCard=None, flightsContainer=None, appent_to_csv_callback = None):
    """
    Creates the main screen for filling out passenger details.
    Manages state for multiple passengers and navigation.
    """
    
    # Initialize passenger data storage for all required fields
    passenger_data: List[Dict[str, str]] = []
    
    # Default structure for a single passenger
    passenger_defaults = {
        "first_name": "", "last_name": "", "birthdate": "", "gender": "",
        "nationality": "", "race": "", "phone": "", "email": "",
    }
    
    # Populate the list with default data for the required number of passengers
    for i in range(total_passengers):
        passenger_data.append(passenger_defaults.copy())

    current_passenger_index = ft.Ref[int]()
    current_passenger_index.current = 0
    
    # Refs for input fields to access their values
    input_refs = {k: ft.Ref[ft.Control]() for k in passenger_defaults.keys()}
    
    # Refs for passenger navigation buttons
    prev_button_ref = ft.Ref[ft.Container]()
    next_button_ref = ft.Ref[ft.Container]()
    
    # Dynamic text for current passenger number
    passenger_title_text = ft.Text(
        f"Passenger 1", 
        size=20, 
        weight=ft.FontWeight.BOLD
    )
    
    # --- Update and Navigation Logic ---
    
    def update_input_fields(e=None):
        """Updates all input fields on the screen to reflect the current passenger's data."""
        p_index = current_passenger_index.current
        data = passenger_data[p_index]
        
        # 1. Update all Flet controls based on the data dictionary
        for key, ref in input_refs.items():
            if ref.current:
                # Set value, ensuring dropdowns get None if value is empty string
                ref.current.value = data.get(key, "") if data.get(key, "") else None
                # Update control display
                ref.current.update()
                
        # 2. Update Passenger header text
        passenger_title_text.value = f"Passenger {p_index + 1}"
        
        # 3. Update Navigator (Buttons)
        is_prev_enabled = p_index > 0
        is_next_enabled = p_index < total_passengers - 1

        # Show/hide navigation buttons
        if prev_button_ref.current:
            prev_button_ref.current.visible = p_index > 0
            prev_button_ref.current.update()
        if next_button_ref.current:
            next_button_ref.current.visible = p_index < total_passengers - 1
            next_button_ref.current.update()
        
        page.update()

    def save_current_passenger_data(e=None):
        """Saves current form data to the passenger_data list."""
        p_index = current_passenger_index.current
        
        # Save values from the refs back to the state dictionary
        for key, ref in input_refs.items():
            if ref.current:
                passenger_data[p_index][key] = ref.current.value if ref.current.value is not None else ""
        
        # Returns True if data is valid for submission, False otherwise
        return validate_current_passenger()

    def validate_current_passenger():
        """A simple validation check (only checking for required fields)."""
        p_index = current_passenger_index.current
        data = passenger_data[p_index]
        
        required_fields = ["first_name", "last_name", "birthdate", "nationality", "gender", "race", "phone", "email"]
        missing_fields = []

        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
        phone_pattern = r"^\+?\d{7,15}$" 
        
        for field in required_fields:
            ref = input_refs.get(field)
            value = data.get(field, "").strip()
        
            # Check empties first
            if not value:
                missing_fields.append(field)
                if ref.current:
                    ref.current.border_color = ft.Colors.RED_600
                    ref.current.update()
                continue
            
            # Reset border if valid so far
            if ref.current:
                ref.current.border_color = ft.Colors.BLUE_GREY_200
                ref.current.update()

            # Email regex validation
            if field == "email" and not re.match(email_pattern, value):
                missing_fields.append("email")
                if ref.current:
                    ref.current.border_color = ft.Colors.RED_600
                    ref.current.update()

            # Phone regex validation
            if field == "phone" and not re.match(phone_pattern, value):
                missing_fields.append("phone")
                if ref.current:
                    ref.current.border_color = ft.Colors.RED_600
                    ref.current.update()
        if missing_fields:
            page.snack_bar = ft.SnackBar(
                ft.Text(f"Passenger {p_index + 1}: Fill required fields", color=ft.Colors.BLUE_GREY_800),
                bgcolor=ft.Colors.RED_600,
                duration=3000
            )
            page.snack_bar.open = True
            page.update()
            return False
        return True
        
    def handle_navigate(direction: int):
        """ Check required fields and show a warning"""
            
        new_index = current_passenger_index.current + direction
        
        if direction > 0:
            if not save_current_passenger_data():
                alert = ft.AlertDialog(
                    title=ft.Text("Error"),
                    content=ft.Text(f"Passenger {current_passenger_index.current + 1}: Please fill all required fields."),
                    actions=[
                        ft.TextButton(
                            "OK", 
                            on_click=lambda e: close_alert()  
                            )],
                    modal=True
                )
                page.dialog = alert
                page.dialog.open = True
                page.update()
                return
        
        if 0 <= new_index < total_passengers:
            current_passenger_index.current = new_index
            update_input_fields()
        
    def close_alert():
        page.dialog.open = False
        page.update()

    def handle_submit(e):
        """Final check and data storage upon clicking CONTINUE."""
        if not save_current_passenger_data():
            return
            
        # Create Passenger objects and print to console
        #print("\n--- FORM SUBMISSION INITIATED ---")
        final_passengers: List[Passenger] = []
        for i, data in enumerate(passenger_data):
            client_number = i + 1
            p = Passenger(
                client_number=client_number,
                first_name=data["first_name"],
                last_name=data["last_name"],
                birthdate=data["birthdate"],
                nationality=data["nationality"],
                race=data["race"],
                phone=data["phone"],
                email=data["email"]
            )
            final_passengers.append(p)
            print(p)

        page.snack_bar = ft.SnackBar(
            ft.Text(f"Successfully processed {len(final_passengers)} passengers. Data printed to terminal.", color=ft.Colors.BLUE_GREY_800),
            bgcolor=ft.Colors.GREEN_600
        )
        page.snack_bar.open = True

        screen.visible = False
        page.update()
        
        # Call the callback with the final passengers
        if on_submit_callback:
            on_submit_callback(final_passengers, selected_flight)
        
    def handle_back(e):
        # Hide the form and show flight selection again

        print("Navigating back to flight selection.")
        screen.visible = False

        if searchCard:
            searchCard.visible = True
        if flightsContainer:
            flightsContainer.visible = True

        page.update()
    
    # --- UI Definition: Navigation Buttons ---
    
    def create_nav_button(label: str, direction: int, ref: ft.Ref[ft.Container]):
        """Creates a styled 'BACK' or 'NEXT' button."""
        return ft.Container(
            content=ft.Text(label, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_800, size=14),
            ref=ref,
            bgcolor=ft.Colors.BLUE_ACCENT_400, # Default blue color
            padding=ft.padding.only(left=15, right=15, top=8, bottom=8),
            border_radius=5,
            alignment=ft.alignment.center,
            on_click=lambda e: handle_navigate(direction),
            ink=True,
        )

    prev_button = create_nav_button("BACK", -1, prev_button_ref)
    prev_button_ref.current.visible = False
    next_button = create_nav_button("NEXT", 1, next_button_ref)
    
    nav_buttons_row = ft.Row([
        prev_button,
        ft.Container(width=10), 
        next_button,
    ], spacing=0, alignment=ft.MainAxisAlignment.END)
    

    header_and_nav_row = ft.Row(
        controls=[
            passenger_title_text,
            ft.Container(expand=True),
            nav_buttons_row if total_passengers > 1 else ft.Container(width=0),
        ],
        vertical_alignment=ft.CrossAxisAlignment.CENTER
    )
    
    # --- UI Definition: Passenger Input Controls ---
    
    #Create the FlightCard instance with the blue accent line
    card1 = create_flight_card(
        flight=selected_flight, 
        line_color=ft.Colors.BLUE_700  
    )

    # 1. Name Section
    name_row = ft.Row([
        ft.Container(expand=True, content=ReusableFormInput("First Name", "Enter first name", True, value_ref=input_refs["first_name"], on_change=save_current_passenger_data, value="")),
        ft.Container(expand=True, content=ReusableFormInput("Last Name", "Enter last name", True, value_ref=input_refs["last_name"], on_change=save_current_passenger_data, value="")),
    ], spacing=15) 


   
    # 2. Key Details Section (Nationality and Race)
    key_details_row = ft.Row([
        # Nationality
        ft.Container(expand=True, content=ReusableFormInput(
            "Nationality", "Select Nationality", True, "dropdown",
            optionsNationality,
            value_ref=input_refs["nationality"], on_change=save_current_passenger_data,width=400
        )),
        # Race
        ft.Container(expand=True, content=ReusableFormInput(
            "Race", "Select Race Category", True, "dropdown",
            optionsRace,
            value_ref=input_refs["race"], on_change=save_current_passenger_data, width=400
        )),
    ], spacing=15)
    


    # 3. Birthdate and Gender
    dob_gender_row = ft.Row([
        ft.Container(expand=True, content=ReusableFormInput("Date of Birth (MM/DD/YYYY)", "01/20/1990", True, input_type="text",
                                                           value_ref=input_refs["birthdate"], on_change=save_current_passenger_data, value="")),
        ft.Container(expand=True, content=ReusableFormInput(
            "Gender", "Select Gender", True, "dropdown",
            options=["Male", "Female", "Non-Binary", "Prefer Not To Say"],
            value_ref=input_refs["gender"], on_change=save_current_passenger_data, width=350
        )),
    ], spacing=15)
    
    # 4. Contact Info Section 
    contact_info_title = ft.Text("Contact Info", size=16, weight=ft.FontWeight.W_600)
    
    contact_row = ft.Row([
        # Phone
        ft.Container(expand=True, content=ReusableFormInput("Phone Number", "Enter phone number", True, input_type="text",
                                                           value_ref=input_refs["phone"], on_change=save_current_passenger_data)),
        # Email
        ft.Container(expand=True, content=ReusableFormInput("Email Address", "Enter email address", True, input_type="text",
                                                           value_ref=input_refs["email"], on_change=save_current_passenger_data)),
    ], spacing=15)
    
    # --- UI Definition: Main Layout and Navigation ---
    
    # 1. Passenger Info Card (White Background)
    passenger_info_card = ft.Container(
        content=ft.Column([
            ft.Text("Passenger Info", size=23, weight=ft.FontWeight.W_600, color=ft.Colors.WHITE),
            header_and_nav_row,
            ft.Text("All fields required unless noted", size=12, color=ft.Colors.WHITE60),
            ft.Divider(height=15, color=ft.Colors.TRANSPARENT),
            
            # --- Passenger Form Fields ---
            ft.Column([ 
                name_row,
                key_details_row,
                dob_gender_row,
                
                #ft.Divider(height=5, color=ft.Colors.TRANSPARENT),
                
                contact_info_title,
                contact_row,
                
            ], spacing=20) 
        ], scroll=ft.ScrollMode.ADAPTIVE),
        width=800,
        height=410,
        #padding=40,
        padding=ft.padding.only(left=40, right=40, top=10, bottom=30),
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=10,
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.BLACK12),
    )

    labelsColors =  ft.Colors.WHITE70
    # 2. Trip Summary Panel
    trip_summary_panel = ft.Container(
        content=ft.Column([
            # Panel Title
            ft.Text("Trip Total", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),

            # Passenger count
            ft.Row([
                ft.Text(f"{total_passengers} Passenger", size=14, color=ft.Colors.WHITE70),
                ft.Container(expand=True),
            ]),

            # Flights cost
            ft.Row([
                ft.Text("Flights", size=14, color=ft.Colors.WHITE70),
                ft.Container(expand=True),
                ft.Text(f"${selected_flight.cost * total_passengers:.2f}", size=14, color=ft.Colors.WHITE70),
            ]),

            # Airport Fee
            ft.Row([
                ft.Text("Airport Fee", size=14, color=ft.Colors.WHITE70),
                ft.Container(expand=True),
                ft.Text(f"${selected_flight.airport_fee * total_passengers:.2f}", size=14, color=ft.Colors.WHITE70),
            ]),

            # Taxes
            ft.Row([
                ft.Text("Taxes", size=14, color=ft.Colors.WHITE70),
                ft.Container(expand=True),
                ft.Text(f"${selected_flight.taxes * total_passengers:.2f}", size=14, color=ft.Colors.WHITE70),
            ]),

            # Discount
            ft.Row([
                ft.Text("Discount", size=14, color=ft.Colors.WHITE70),
                ft.Container(expand=True),
                ft.Text(f"${selected_flight.discount * total_passengers:.2f}", size=14, color=ft.Colors.WHITE70),
            ]),

            ft.Divider(height=1, color=ft.Colors.BLUE_GREY_600),

            # Amount Due
            ft.Row([
                ft.Text("Amount Due", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Container(expand=True),
                ft.Text(f"${selected_flight.finalCost * total_passengers:.2f} USD", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.RED_400),
            ]),

            ft.Container(height=20),

            # Continue Button
            ft.Container(
                content=ft.Text("CONTINUE TO REVIEW & PAY", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                bgcolor=ft.Colors.RED_600,
                padding=ft.padding.all(15),
                border_radius=5,
                alignment=ft.alignment.center,
                on_click=handle_submit,
                ink=True,
                width=300
            ),

            # Back Button Main
            ft.Container(
                content=ft.Text("BACK", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                bgcolor=ft.Colors.BLUE_GREY_700,
                border=ft.border.all(1, ft.Colors.BLACK26),
                padding=ft.padding.all(15),
                border_radius=5,
                alignment=ft.alignment.center,
                on_click=handle_back,
                ink=True,
                width=300,
                margin=ft.margin.only(top=10)
            )

        ], width=300),
        padding=20,
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=10,
        shadow=ft.BoxShadow(spread_radius=1, blur_radius=10, color=ft.Colors.BLACK12),
        expand=True
    )

    
    # 3. Final Screen Layout
    screen = ft.Row([
        # Form Column 
        ft.Column([
            card1,
            ft.Container(height=2),
            passenger_info_card
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, expand=2),
        
        ft.Container(width=20),
        
        # Summary Panel Column 
        ft.Column([
            trip_summary_panel
        ], horizontal_alignment=ft.CrossAxisAlignment.START, expand=1, scroll=ft.ScrollMode.ADAPTIVE)
        
    ], 
    vertical_alignment=ft.CrossAxisAlignment.START,
    scroll=ft.ScrollMode.ADAPTIVE, 
    expand=True,
    )
    
    page.on_connect = update_input_fields 
    
    return screen