import flet as ft
from datetime import datetime
from aeroiberoBackEnd import destinations, book_route
from flightsModified import *


# Print cities converted
def printCitys(CITY_OPTIONS):
    # Example: printing to check
    for opt in CITY_OPTIONS:
        print(opt.key, "-", opt.text, "-", opt.data)

# Convert the destination options to dropdown options
def optionToDropdown(destinations):
    CITY_OPTIONS = []
    used_keys = set()

    for i, (country, city, airport) in enumerate(destinations, start=1):
        # Unique key for dropdown
        key = city[:3].upper()
        if key[2] == " ":
            key = key[:2] + city[3].upper()

        original_key = key
        counter = 1
        while key in used_keys:
            key = f"{original_key}{counter}"
            counter += 1
        used_keys.add(key)
        
        display_text = f"{city}, {country}"
        
        CITY_OPTIONS.append(
            ft.dropdown.Option(
                key, 
                text=display_text,  # Info to display
                data={        # Extra info
                    "id": i-1,
                    "airport": airport,
                    "country": country,
                    "city": city
                }
            )
        )
    return CITY_OPTIONS

# Method to format duration
def format_duration(td):
    """Convert timedelta to 'Xh Ym' string."""
    total_minutes = int(td.total_seconds() // 60)
    hours, minutes = divmod(total_minutes, 60)
    return f"{hours}h {minutes}m"

# Method that convert an itinerary dictionary to a single object
def itineraryToFlightCard(itinerary: Itinerary, optimization: str = None) -> FlightCardInfo:
    if not itinerary or not itinerary.flights:
        return None

    first_flight = itinerary.flights[0]
    last_flight = itinerary.flights[-1]

    # Format strings
    departure_str = first_flight.departure_time.strftime("%I:%M%p")  # e.g. "06:01PM"
    arrival_str = last_flight.arrival_time.strftime("%I:%M%p")
    date_str = first_flight.departure_time.strftime("%a, %b %d")     # e.g. "Fri, Oct 03"
    duration_str = format_duration(itinerary.total_time)

    return FlightCardInfo(
        flight_number=first_flight.flight_number,
        origin=first_flight.origin,
        destination=last_flight.destination,
        departure_time=departure_str,
        arrival_time=arrival_str,
        cost=sum(f.cost for f in itinerary.flights),
        taxes=sum(f.taxes for f in itinerary.flights),
        duration=duration_str,
        date=date_str,
        scales="NonStop" if len(itinerary.flights) == 1 else f"{len(itinerary.flights)-1} scales",
        discount=sum(f.discount for f in itinerary.flights),
        airport_fee = sum(f.airport_fee for f in itinerary.flights),
        finalCost = itinerary.total_cost,
        itinerary=itinerary, 
        optimization=optimization
    )

CITY_OPTIONS = optionToDropdown(destinations)
