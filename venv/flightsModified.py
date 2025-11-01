import uuid
from datetime import timedelta


class Flight:
    def __init__(self, flight_number, origin, destination, departure_time, arrival_time, cost,
                 distance=None, flight_type="national", airport_fee=0, taxes=0,
                 customs_time=0, wait_time=0, discount=0.0, only_flight_time=0,
                 gate=1, door=1):
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.cost = cost
        self.distance = distance
        self.flight_type = flight_type  # "national" or "international"
        self.airport_fee = airport_fee
        self.taxes = taxes
        self.customs_time = customs_time  # minutes
        self.wait_time = wait_time        # minutes
        self.discount = discount          # prize
        self.duration = self.compute_duration()
        self.only_flight_time = only_flight_time  # minutes
        self.gate = gate
        self.door = door

    def compute_duration(self):
        return self.arrival_time - self.departure_time

    def total_flight_cost(self):
        """Base cost + airport fee + taxes, with discount applied."""
        base = self.cost + self.airport_fee + self.taxes
        return base - self.discount

    def to_dict(self):
        return {
            "flightNumber": self.flight_number,
            "origin": self.origin,
            "destination": self.destination,
            "departureTime": self.departure_time.isoformat(),
            "arrivalTime": self.arrival_time.isoformat(),
            "durationMinutes": int(self.duration.total_seconds() // 60),
            "distanceKm": self.distance,
            "flightType": self.flight_type,
            "airportFee": self.airport_fee,
            "taxes": self.taxes,
            "customsTimeMinutes": self.customs_time,
            "waitTimeMinutes": self.wait_time,
            "discountDolars": self.discount,
            "baseCost": self.cost,
            "totalCost": self.total_flight_cost(),
            "timeOnlyFlightMinutes": self.only_flight_time,
            "gate":self.gate,
            "door":self.door
        }


class Itinerary:
    def __init__(self, flights):
        self.flights = flights

    @property
    def origin(self):
        return self.flights[0].origin if self.flights else None

    @property
    def destination(self):
        return self.flights[-1].destination if self.flights else None

    @property
    def total_duration(self):
        """Pure time from first departure to last arrival (no waits/customs)."""
        if not self.flights:
            return None
        total_minutes = sum(f.only_flight_time for f in self.flights)
        return timedelta(minutes=total_minutes)
    
    @property
    def total_time(self):
        """Total journey time = flight span + all customs/waits."""
        if not self.flights:
            return None
        return self.flights[-1].arrival_time - self.flights[0].departure_time
    
    @property
    def total_cost(self):
        """Sum of all discounted flight costs."""
        return sum(f.total_flight_cost() for f in self.flights)

    def to_dict(self):
        return {
            "origin": self.origin,
            "destination": self.destination,
            "flights": [f.to_dict() for f in self.flights],
            "totalDurationMinutes": int(self.total_duration.total_seconds() // 60)
            if self.total_duration else None,
            "totalJourneyMinutes": int(self.total_time.total_seconds() // 60)
            if self.total_time else None,
            "totalCost": self.total_cost
        }
    
    def __eq__(self, other):
        if not isinstance(other,Itinerary):
            return False
        return self.__dict__ == other.__dict__


class Passenger:
    def __init__(self, client_number, first_name, last_name, birthdate,
                 nationality, race, phone, email):
        self.client_number = client_number
        self.first_name = first_name
        self.last_name = last_name
        self.birthdate = birthdate
        self.nationality = nationality
        self.race = race
        self.phone = phone
        self.email = email
        self.bookings = []

    def add_booking(self, booking):
        self.bookings.append(booking)

    def to_dict(self, include_bookings=False):
        data = {
            "clientNumber": self.client_number,
            "firstName": self.first_name,
            "lastName": self.last_name,
            "birthdate": self.birthdate,
            "nationality": self.nationality,
            "race": self.race,
            "phone": self.phone,
            "email": self.email
        }
        if include_bookings:
            data["bookings"] = [b.booking_id for b in self.bookings]
        return data

    def __str__(self):
        return f"{self.first_name} {self.last_name} (#{self.client_number})"


class Booking:
    def __init__(self, itinerary, passengers):
        self.booking_id = str(uuid.uuid4())
        self.itinerary = itinerary
        self.passengers = passengers

        # Register this booking to each passenger
        for p in passengers:
            p.add_booking(self)

    def total_cost(self):
        return self.itinerary.total_cost * len(self.passengers)

    def to_dict(self, include_passenger_details=True):
        return {
            "bookingId": self.booking_id,
            "itinerary": self.itinerary.to_dict(),
            "passengers": [p.to_dict() for p in self.passengers]
            if include_passenger_details else [p.client_number for p in self.passengers],
            "totalCost": self.total_cost()
        }

class FlightCardInfo:
    def __init__(self, flight_number, origin, destination, departure_time, arrival_time, cost, taxes, duration = None, date = None, scales="NonStop",  discount=0, airport_fee=0, finalCost = 0, itinerary=None, optimization = None):
        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.cost = cost
        self.taxes = taxes
        self.duration = duration
        self.date = date
        self.scales = scales
        self.discount = discount
        self.airport_fee = airport_fee
        self.finalCost = finalCost
        self.itinerary = itinerary
        self.optimization = optimization
    
    def __str__(self):
        return (
            f"Flight {self.flight_number} | {self.origin} → {self.destination}\n"
            f"Date: {self.date} | Departure: {self.departure_time} | Arrival: {self.arrival_time}\n"
            f"Duration: {self.duration} | Scales: {self.scales}\n"
            f"Cost: ${self.cost} | Taxes: ${self.taxes} | Final: ${self.finalCost} | Optimization: ${self.optimization}"
        )
    
    def __eq__(self, other):
        if not isinstance(other, FlightCardInfo):
            return False
        return self.__dict__ == other.__dict__

    def to_dict(self):
        return {
            "flightNumber": self.flight_number,
            "origin": self.origin,
            "destination": self.destination,
            "departureTime": self.departure_time,
            "arrivalTime": self.arrival_time,
            "cost": self.cost,
            "taxes": self.taxes,
            "duration": self.duration,
            "date": self.date,
            "scales": self.scales,
            "discount": self.discount,
            "airport_fee": self.airport_fee,
            "finalCost": self.finalCost,
            "optimization": self.optimization
        }
    
    def get_final_cost(self):
        return self.finalCost