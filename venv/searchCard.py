import flet as ft
from datetime import date


class FlightRequest:
    """Class to hold all flight search parameters."""
    def __init__(self, origin: str, destination: str, originId: int, destinationId: int,date: date, total_passengers: int):
        self.origin = origin
        self.originId = originId
        self.destination = destination
        self.destinationId = destinationId
        self.date = date
        self.total_passengers = total_passengers
    
    def __str__(self):
        return (f"FlightRequest(Origin: {self.originId} → {self.origin}, Destination: {self.destinationId} → {self.destination}, "
                f"Date: {self.date.strftime('%Y-%m-%d')}, Passengers: {self.total_passengers})")


def AirportInput(page: ft.Page, code: str, city: str, on_click_handler) -> ft.Column:
    """
    Creates a clickable airport code and city label column. 
    (Kept for compatibility with TypeDatePassengerInput structure, though not directly used for city selection now)
    """
    
    airport_code = ft.Container(
        content=ft.Text(
            code,
            size=60,
            weight=ft.FontWeight.W_300,
            color=ft.Colors.WHITE,
        ),
        on_click=on_click_handler,
        alignment=ft.alignment.center, 
        expand=True,
    )
    
    city_label = ft.Text(
        city,
        size=12,
        color=ft.Colors.WHITE60,
    )
    
    return ft.Column(
        [
            airport_code,
            city_label,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0, 
        expand=True
    )

def TypeDatePassengerInput(page: ft.Page, label: str, value: str, icon, on_click_handler, txtSize: int = 20) -> ft.Column:
    """Creates a generic clickable input for type, date, or passenger count."""
    
    main_input = ft.Container(
        content=ft.Row([
            ft.Text(
                value,
                size=txtSize,
                color=ft.Colors.WHITE,
                weight=ft.FontWeight.W_500
            ),
            ft.Icon(icon, color=ft.Colors.WHITE54, size=16),
        ], spacing=5, alignment=ft.MainAxisAlignment.CENTER),
        on_click=on_click_handler,
        alignment=ft.alignment.center,
        expand=True,
    )

    input_label = ft.Text(
        label,
        size=12,
        color=ft.Colors.WHITE60,
    )
    
    return ft.Column(
        [
            main_input,
            input_label
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=2, 
        expand=True
    )

# --- Modular Passenger Counter (Fixed State Management) ---

def PassengerCounter(page: ft.Page, name: str, description: str, category_key: str, min_value: int, max_value: int, current_count_ref, update_callback):
    """
    Creates a modular counter row for a passenger category.
    Handles internal state for min/max button enablement.
    """
    
    # 1. Initialize Text Control
    count_text = ft.Text(
        str(current_count_ref[category_key]), 
        size=16, 
        weight=ft.FontWeight.BOLD, 
        width=20, 
        text_align=ft.TextAlign.CENTER
    )

    # 2. Define Button Visual States (References)
    is_decrement_enabled = current_count_ref[category_key] > min_value
    is_increment_enabled = current_count_ref[category_key] < max_value

    # Decrement Icon and Container
    decrement_icon = ft.Icon(
        ft.Icons.REMOVE, 
        size=16, 
        color=ft.Colors.BLACK if is_decrement_enabled else ft.Colors.WHITE30
    )
    decrement_button = ft.Container(
        content=decrement_icon,
        width=30, height=30, border_radius=15, 
        border=ft.border.all(1, ft.Colors.WHITE30),
        bgcolor=ft.Colors.WHITE if is_decrement_enabled else ft.Colors.BLUE_GREY_900,
        alignment=ft.alignment.center,
        ink=is_decrement_enabled,
        tooltip="Decrement"
    )

    # Increment Icon and Container
    increment_icon = ft.Icon(
        ft.Icons.ADD, 
        size=16, 
        color=ft.Colors.BLACK if is_increment_enabled else ft.Colors.WHITE30
    )
    increment_button = ft.Container(
        content=increment_icon,
        width=30, height=30, border_radius=15,
        border=ft.border.all(1, ft.Colors.WHITE30),
        bgcolor=ft.Colors.WHITE if is_increment_enabled else ft.Colors.BLUE_GREY_900,
        alignment=ft.alignment.center,
        ink=is_increment_enabled,
        tooltip="Increment"
    )

    # 3. State Update Logic
    def update_button_state():
        """Updates the visual state of buttons based on current counts."""
        
        # Decrement Button State
        is_dec_now_enabled = current_count_ref[category_key] > min_value
        decrement_button.ink = is_dec_now_enabled
        decrement_button.on_click = handle_decrement if is_dec_now_enabled else None
        decrement_button.bgcolor = ft.Colors.WHITE if is_dec_now_enabled else ft.Colors.BLUE_GREY_900
        decrement_icon.color = ft.Colors.BLACK if is_dec_now_enabled else ft.Colors.WHITE30

        # Increment Button State
        is_inc_now_enabled = current_count_ref[category_key] < max_value
        increment_button.ink = is_inc_now_enabled
        increment_button.on_click = handle_increment if is_inc_now_enabled else None
        increment_button.bgcolor = ft.Colors.WHITE if is_inc_now_enabled else ft.Colors.BLUE_GREY_900
        increment_icon.color = ft.Colors.BLACK if is_inc_now_enabled else ft.Colors.WHITE30
    

    # 4. Handlers for button clicks
    def handle_increment(e):
        if current_count_ref[category_key] < max_value:
            current_count_ref[category_key] += 1
            count_text.value = str(current_count_ref[category_key])
            update_button_state()
            update_callback()
            page.update()

    def handle_decrement(e):
        if current_count_ref[category_key] > min_value:
            current_count_ref[category_key] -= 1
            count_text.value = str(current_count_ref[category_key])
            update_button_state()
            update_callback()
            page.update()

    # 5. Attach Initial Click Handlers
    decrement_button.on_click = handle_decrement if is_decrement_enabled else None
    increment_button.on_click = handle_increment if is_increment_enabled else None
    
    # 6. Final Controls Row
    controls = ft.Row([
        decrement_button,
        count_text,
        increment_button
    ], alignment=ft.MainAxisAlignment.END, spacing=10)

    # 7. Return Main Column
    return ft.Column(
        [
            ft.Row(
                [
                    ft.Column([
                        ft.Text(name, size=16, weight=ft.FontWeight.W_500, color=ft.Colors.WHITE),
                        ft.Row([
                            ft.Text(description, size=12, color=ft.Colors.WHITE54),
                            ft.Icon(ft.Icons.INFO_OUTLINE, size=12, color=ft.Colors.WHITE54)
                        ], spacing=5)
                    ], spacing=2),
                    controls
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                height=60
            ),
            ft.Divider(height=1, color=ft.Colors.WHITE10),
        ],
        spacing=0
    )


def AirportCityDropdown(airport_code_ref: ft.Text, airport_city_ref: ft.Text, modal_container: ft.Container, dropdown_control: ft.Dropdown) -> ft.Column:
    """
    Creates the visual input for Origin/Destination that displays the selected 
    code/city and opens a modal with the dropdown when clicked.
    
    FIX: Now takes the modal container and the dropdown control explicitly.
    """
    
    def open_dropdown(e):
        """Shows the dropdown/city selection modal."""
        dropdown_control.value = airport_code_ref.value 
        modal_container.visible = True
        modal_container.update()
        
    return ft.Column(
        [
            ft.Container(
                content=airport_code_ref,
                on_click=open_dropdown,
                alignment=ft.alignment.center, 
                expand=True,
            ),
            airport_city_ref,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0, 
        expand=True
    )


def FlightSearchCard(page: ft.Page, on_search_callback=None, CITY_OPTIONS: list = None):
    """Creates the main flight search container with interactive inputs."""
    # 1. State Management for Origin/Destination
    
    # Initial values for Origin (ft.Text controls to be updated)
    origin_code = ft.Text(CITY_OPTIONS[0].key, size=60, weight=ft.FontWeight.W_300, color=ft.Colors.WHITE)
    origin_city = ft.Text(CITY_OPTIONS[0].text, size=12, color=ft.Colors.WHITE60)
    origin_id = CITY_OPTIONS[0].data['id']

    # Initial values for Destination (ft.Text controls to be updated)
    destination_code = ft.Text(CITY_OPTIONS[3].key, size=60, weight=ft.FontWeight.W_300, color=ft.Colors.WHITE)
    destination_city = ft.Text(CITY_OPTIONS[3].text, size=12, color=ft.Colors.WHITE60)
    destination_id = CITY_OPTIONS[3].data['id']

    # 2. Dropdown Modals (Origin/Destination)
    def create_city_dropdown_modal(label: str, initial_key: str, on_change_handler):
        """Creates the container (acting as a modal) for a city dropdown."""
        dropdown_control = ft.Dropdown(
            label=f"Select {label} Airport/City",
            options=CITY_OPTIONS,
            value=initial_key,
            width=300,
            on_change=on_change_handler,
            bgcolor=ft.Colors.BLUE_GREY_700,
            border_color=ft.Colors.RED_600,
            color=ft.Colors.WHITE,
        )
        
        modal_content = ft.Container(
            content=ft.Column([
                dropdown_control,
                # Note: The on_change handler is responsible for hiding the modal now
                ft.TextButton("Close", on_click=lambda e: modal.visible and modal.hide(e)), 
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=20,
            width=340,
            height=120, 
            bgcolor=ft.Colors.BLUE_GREY_800,
            border_radius=ft.border_radius.all(10),
            shadow=ft.BoxShadow(spread_radius=2, blur_radius=15, color=ft.Colors.BLACK54),
        )
        
        modal = ft.Container(
            content=modal_content,
            visible=False,
            alignment=ft.alignment.center,
            # Position it roughly over the airport input area
            #left=page.width * 0.5 - 170, # Center roughly
            left = 69,
            top=145, 
        )
        
        def hide_modal(e):
            modal.visible = False
            page.update()
        
        modal.hide = hide_modal # Attach hide method for easy access
        
        page.overlay.append(modal)
        return modal, dropdown_control

    # Modal for Origin
    def handle_origin_change(e):
        nonlocal origin_id
        selected_option = next((opt for opt in CITY_OPTIONS if opt.key == e.control.value), None)
        if selected_option:
            origin_code.value = selected_option.key
            origin_city.value = selected_option.text
            origin_id= selected_option.data['id']
        origin_modal.hide(None)
        page.update()
        
    origin_modal, origin_dropdown = create_city_dropdown_modal("Origin", origin_code.value, handle_origin_change)
    
    # Modal for Destination
    def handle_destination_change(e):
        nonlocal destination_id
        selected_option = next((opt for opt in CITY_OPTIONS if opt.key == e.control.value), None)
        if selected_option:
            destination_code.value = selected_option.key
            destination_city.value = selected_option.text
            destination_id= selected_option.data['id']
        destination_modal.hide(None)
        page.update()

    destination_modal, destination_dropdown = create_city_dropdown_modal("Destination", destination_code.value, handle_destination_change)
    
    # 3. Passenger State Management (from original code)
    passenger_counts = {
        "adults": 1,
        "children": 0,
    }

    passenger_main_text_control = ft.Text(
        "1 Passenger (1A)", 
        size=15, 
        color=ft.Colors.WHITE, 
        weight=ft.FontWeight.W_500
    )
    
    passenger_modal = ft.Container()
    
    def close_passenger_dialog(e):
        passenger_modal.visible = False
        page.update()

    def update_passenger_ui(e=None):
        total_passengers = passenger_counts["adults"] + passenger_counts["children"]
        
        main_text = f"{total_passengers} Passenger"
        if total_passengers != 1:
            main_text += "s"
        
        summary_parts = []
        if passenger_counts["adults"] > 0:
            summary_parts.append(f"{passenger_counts['adults']}A")
        if passenger_counts["children"] > 0:
            summary_parts.append(f"{passenger_counts['children']}C")
            
        main_text = f"{main_text} ({','.join(summary_parts)})"
            
        passenger_main_text_control.value = main_text
        page.update()
    
    # 4. Date Picker setup (from original code) 
    selected_date = ft.Text(date.today().strftime("%b %d"), size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_500)
    current_date_selection = date.today() # Store the actual date object

    def handle_date_change(e):
        nonlocal current_date_selection
        if e.control.value:
            current_date_selection = e.control.value
            selected_date.value = current_date_selection.strftime("%b %d")
            page.update()

    date_picker = ft.DatePicker(
        on_change=handle_date_change,
        first_date=date.today(),
        value=date.today(), 
    )
    page.overlay.append(date_picker)
    
    def open_date_picker(e):
        date_picker.open = True
        page.update()
    
    # 5. Passenger Dialog Implementation (from original code)
    passenger_dialog_content = ft.Column(
        [
            ft.Text("Passengers", size=21, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            ft.Divider(color=ft.Colors.WHITE10),
            
            PassengerCounter(
                page, "Adults", "Age 16 or over on date of travel", "adults", 1, 9, passenger_counts, update_passenger_ui
            ),
            PassengerCounter(
                page, "Children", "Age 2-15 on date of travel", "children", 0, 8, passenger_counts, update_passenger_ui
            ),

            ft.Container(
                content=ft.Row([
                    ft.Icon(ft.Icons.INFO_OUTLINE, color=ft.Colors.BLUE_400),
                    ft.Column([
                        ft.Text("If you're a Large Family...", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                        ft.Text("Tell us in the next step to get your discount.", size=10, color=ft.Colors.WHITE70),
                    ], spacing=2, expand=True)
                ], spacing=10),
                padding=8,
                border_radius=5,
                bgcolor=ft.Colors.with_opacity(0.2, ft.Colors.BLUE_400),
                margin=ft.margin.only(top=10, bottom=10)
            ),
            
            ft.Container(
                content=ft.Text("DONE", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                bgcolor=ft.Colors.RED_600,
                padding=ft.padding.all(12),
                border_radius=5,
                alignment=ft.alignment.center,
                on_click=close_passenger_dialog,
                ink=True,
            )
        ],
        spacing=10,
        scroll=ft.ScrollMode.ADAPTIVE,
        width=302
    )

    passenger_modal.content = ft.Container(
        content=passenger_dialog_content,
        padding=ft.padding.all(20),
        width=340,
        height=300, 
        bgcolor=ft.Colors.BLUE_GREY_800,
        border_radius=ft.border_radius.all(20),
        shadow=ft.BoxShadow(spread_radius=2, blur_radius=15, color=ft.Colors.with_opacity(0.5, ft.Colors.BLACK), offset=ft.Offset(0, 0)),
    )
    # Positioning the passenger modal (It appears near the passenger input)
    passenger_modal.top = 160
    passenger_modal.right = 100
    passenger_modal.visible = False
    
    page.overlay.append(passenger_modal)
    page.update()

    def open_passenger_dialog(e):
        passenger_modal.visible = True
        page.update()

    
    def handle_search_click(e):
        # 1. Gather Data
        total_passengers = passenger_counts["adults"] + passenger_counts["children"]
        
        # 2. Create the FlightRequest object
        request_obj = FlightRequest(
            origin=origin_code.value,
            originId = origin_id,
            destination=destination_code.value,
            destinationId=destination_id,
            date=current_date_selection,
            total_passengers=total_passengers
        )
        
        # 3. Print the object and display the result
        print(str(request_obj))
        
        if on_search_callback:
            on_search_callback(request_obj)

        # Optional: Display in a Snackbar
        page.snack_bar = ft.SnackBar(
            ft.Text(f"Search Requested Inner: {str(request_obj)}", size=14, color=ft.Colors.WHITE),
            bgcolor=ft.Colors.GREEN_700,
            duration=4000
        )
        page.snack_bar.open = True
        page.update()
    # -----------------------------------

    # 6. Main Row of Inputs (Updated with new AirportCityDropdown and handlers)
    controls_row = ft.Row(
        controls=[
            # 1. FROM (Uses new AirportCityDropdown structure)
            AirportCityDropdown(origin_code, origin_city, origin_modal, origin_dropdown),
            # Invisible container for click that was causing issues, removed it and added on_click to AirportCityDropdown's internal container.
            
            # The Swap Icon
            ft.Icon(ft.Icons.COMPARE_ARROWS_SHARP, color=ft.Colors.RED_600, size=24),

            # 2. TO (Uses new AirportCityDropdown structure)
            AirportCityDropdown(destination_code, destination_city, destination_modal, destination_dropdown),
            # Invisible container for click, removed.
            
            # Separator Line (Vertical)
            ft.VerticalDivider(width=1, color=ft.Colors.WHITE24),
            
            # 3. Trip Type (One Way)
            TypeDatePassengerInput(
                page, 
                "Trip Type", 
                "One Way", 
                ft.Icons.ARROW_DROP_DOWN, 
                lambda e: print("Trip Type selection clicked")
            ),

            # Separator Line (Vertical)
            ft.VerticalDivider(width=1, color=ft.Colors.WHITE24),

            # 4. Date (Oct 19) - Uses the date state management
            ft.Column(
                [
                    ft.Container(
                        content=ft.Row([
                            selected_date,
                            ft.Icon(ft.Icons.CALENDAR_MONTH_OUTLINED, color=ft.Colors.WHITE54, size=16),
                        ], spacing=5, alignment=ft.MainAxisAlignment.CENTER),
                        on_click=open_date_picker,
                        alignment=ft.alignment.center,
                        expand=True,
                    ),
                    ft.Text("Date", size=12, color=ft.Colors.WHITE60),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=2, 
                expand=True
            ),

            # Separator Line (Vertical)
            ft.VerticalDivider(width=1, color=ft.Colors.WHITE24),

            # 5. Passengers (Dynamic display, opens dialog)
            ft.Column(
                [
                    ft.Container(
                        content=ft.Row([
                            passenger_main_text_control,
                            ft.Icon(ft.Icons.ARROW_DROP_DOWN, color=ft.Colors.WHITE54, size=16),
                        ], spacing=5, alignment=ft.MainAxisAlignment.CENTER),
                        on_click=open_passenger_dialog,
                        alignment=ft.alignment.center,
                        expand=True,
                    ),
                    ft.Text("Passenger Count", size=12, color=ft.Colors.WHITE60),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=2, 
                expand=True
            ),


            # 6. SEARCH Button (Updated handler)
            ft.Container(
                content=ft.Text(
                    "SEARCH", 
                    color=ft.Colors.WHITE, 
                    weight=ft.FontWeight.BOLD,
                    size=16
                ),
                bgcolor=ft.Colors.RED_600,
                padding=ft.padding.all(20),
                border_radius=5,
                on_click=handle_search_click, # <<< New search handler
                ink=True,
                width=120, 
                alignment=ft.alignment.center,
                height=60
            )
        ],
        # Added expand=True to controls_row and ensured expand is on the children 
        # to ensure the columns take available space for better UI adaptation
        spacing=20,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    # Main Card Container 
    searchGeneralContainer = ft.Container(
        content=controls_row,
        width=1200, 
        height=105, 
        bgcolor=ft.Colors.BLUE_GREY_800, 
        border_radius=ft.border_radius.all(25), 
        padding=ft.padding.only(left=15, right=20, top=0, bottom=10),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=10,
            color=ft.Colors.with_opacity(0.2, ft.Colors.BLACK),
            offset=ft.Offset(0, 0),
            blur_style=ft.ShadowBlurStyle.OUTER,
        )
    )

    return searchGeneralContainer