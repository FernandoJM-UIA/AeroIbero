import flet as ft
import json
import csv
from navBar import build_navbar
from searchCard import *
from flightCards import *
from formCheck import *
from auxiliarBack import CITY_OPTIONS, itineraryToFlightCard
from aeroiberoBackEnd import book_route, destinations
from flightsModified import FlightCardInfo, Flight, Passenger, Booking
from ticket4 import generateTickets
from csvFunctions import *

CITY_OPTIONS_EXAMPLE = [ 
    ft.dropdown.Option("MEX", text="Mexico City"), 
    ft.dropdown.Option("JFK", text="New York City"), 
    ft.dropdown.Option("LHR", text="London"), 
    ft.dropdown.Option("PAH", text="Barkley Regd"), 
    ft.dropdown.Option("CDG", text="Paris"), 
    ]

def main(page: ft.Page):
    num_passengers = 1
    def flightCardsContainer(page: ft.Page, flights_list=None):
        if flights_list is None:
            flights_list = []

        # Flight cards 
        flight_cards = [
            FlightCard(f["flight"], label_content=f["label"], label_color=f["color"])
            for f in flights_list
        ]

        # Column with header + flight cards
        column_content = ft.Column(
            [
                ft.Text("Flights Available", size=30, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                *flight_cards  # unpack cards
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            scroll=ft.ScrollMode.ADAPTIVE,
        )

        return ft.Container(
            content=column_content,
            padding=20,
            expand=True,
            visible=bool(flights_list)  
        )


    def getAvailableFlights(request_obj: FlightRequest):
        """
        #  Flight data
        flight_low_fare = Flight("624", "MEX", "JFK", "2:30pm", "9:34pm", 321.00)
        flight_discount = Flight("180", "MEX", "JFK", "11:00am", "4:50pm", 450.00, discount=0.15)
        flight_standard = Flight("500", "MEX", "JFK", "9:00am", "3:30pm", 380.00)

        availableFlights = [
            {"flight": flight_low_fare, "label": "Lowest Fare", "color": ft.Colors.RED_600},
            {"flight": flight_discount, "label": "15% Off!", "color": ft.Colors.PURPLE_ACCENT_400},
            {"flight": flight_standard, "label": None, "color": None},
        ]
        """ 
        # Get Data
        itinerary_low_fare = book_route(
            weight_matrix=None, full_matrix=None, destinations=destinations,
            start_idx=request_obj.originId,   
            end_idx=request_obj.destinationId,     
            departure_datetime=request_obj.date, 
            criteria="price" 
        )
        itinerary_low_distance = book_route(
            weight_matrix=None, full_matrix=None, destinations=destinations,
            start_idx=request_obj.originId,   
            end_idx=request_obj.destinationId,     
            departure_datetime=request_obj.date, 
            criteria="distance" 
        )
        itinerary_low_time = book_route(
            weight_matrix=None, full_matrix=None, destinations=destinations,
            start_idx=request_obj.originId,   
            end_idx=request_obj.destinationId,     
            departure_datetime=request_obj.date, 
            criteria="time" 
        )
        
        flight_low_fare = itineraryToFlightCard(itinerary_low_fare, "price")
        flight_distance = itineraryToFlightCard(itinerary_low_distance, "distance")
        flight_time = itineraryToFlightCard(itinerary_low_time, "time")
        
        availableFlights = [
            {"flight": flight_low_fare, "label": "Lowest Fare", "color": ft.Colors.RED_600},
            {"flight": flight_distance, "label": "Lowest Distance", "color": ft.Colors.PURPLE_ACCENT_400},
            {"flight": flight_time, "label": "Lowest Time", "color": ft.Colors.GREEN_ACCENT_400},
        ]
        print("\nBOOKING LOW FARE JSON:")
        print(json.dumps(itinerary_low_fare.to_dict(), indent=4))  
        print("\nFlash Cards\n")
        print(json.dumps(flight_low_fare.to_dict(), indent=4))
        print("\nBOOKING LOW TIME JSON:")
        print(json.dumps(itinerary_low_time.to_dict(), indent=4))  
        print("\nBOOKING LOW DISTANCE JSON:")
        print(json.dumps(itinerary_low_distance.to_dict(), indent=4))  
        return availableFlights

    def onSearchFlights(request_obj: FlightRequest):
        nonlocal num_passengers
        num_passengers = request_obj.total_passengers

        print("[MAIN] Search requested from main:", request_obj)

        itinerary = book_route(
            weight_matrix=None, full_matrix=None, destinations=destinations,
            start_idx=request_obj.originId,   
            end_idx=request_obj.destinationId,     
            departure_datetime=request_obj.date, 
            criteria="price" # price, distance, time
        )

        # JSON outputs
        #print("\nBOOKING 1 JSON:")
        #print(json.dumps(itinerary.to_dict(), indent=4))  

        # Get available flights
        newFlights = getAvailableFlights(request_obj)
        flightsContainer.content.controls = [
            FlightCard(
                f["flight"], 
                label_content=f["label"], 
                label_color=f["color"],
                on_select=onFlightSelected
                ) for f in newFlights]
        
        # Show available flights
        flightsContainer.visible = True
        page.update()

    optionsNational=["Mediterrano", "Narniano", "Ozniano"]
    optionsRace = read_csv_to_list("./optionsRace.csv")


    def onFlightSelected(flightSelect: FlightCardInfo):
        print("User selected flight:", flightSelect.flight_number, flightSelect.origin, flightSelect.destination, flightSelect.finalCost)
        
        # Hidde available flights
        searchCard.visible = False
        flightsContainer.visible = False

        # Show passenger form
        formElement = PassengerFormScreen(page, flightSelect, num_passengers, on_submit_callback=onPassengerSubmitted, optionsNationality=optionsNational, optionsRace = optionsRace, searchCard=searchCard, flightsContainer=flightsContainer)
        page_content.controls.append(formElement)
        formElement.visible = True
        page.update()


    def onPassengerSubmitted(passengers: list[Passenger], flightSelect: FlightCardInfo):
        print("Passengers received in main:", passengers)
        itinerary = flightSelect.itinerary
        booking = Booking(itinerary, passengers)
        print("Booking created succesfully:")
        print(json.dumps(booking.to_dict(), indent=4))  

        tickets = generateTickets(booking)
        for ticket in tickets:
            tickets_column.controls.append(ticket)
            tickets_column.controls.append(ft.Container(height=10))
            #page_content.controls.append(ticket)
            #page_content.controls.append(ft.Container(height=10))

        tickets_column.visible = True    
        page.update()

    # Containers
    searchCard = FlightSearchCard(page, on_search_callback=onSearchFlights, CITY_OPTIONS=CITY_OPTIONS)
    flightsContainer = flightCardsContainer(page, flights_list=[])  # start hidden
    tickets_column = ft.Column(
        controls=[
            ft.Text("Tickets", size=30, weight=ft.FontWeight.BOLD),
            ft.Divider(height=1, color=ft.Colors.WHITE24, thickness=1),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20,
        scroll=ft.ScrollMode.ADAPTIVE, 
        visible=False, 
        expand=True 
    )

    page.title = "AeroIbero Airline Page"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900
    page.padding = 0
    page.vertical_alignment = ft.MainAxisAlignment.START

    page.appbar = build_navbar()

    page_content = ft.Column(
        [
            # White Line separator
            ft.Container(height=1, bgcolor=ft.Colors.WHITE24),
            ft.Container(height=40), 
            
            # Search Section
            searchCard,

            # Availables Flights
            ft.Container(height=10), 
            flightsContainer,

            tickets_column,
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, 
        spacing=0,
        expand=True,
    )

    page.add(page_content)

if __name__ == "__main__":
    ft.app(target=main)
