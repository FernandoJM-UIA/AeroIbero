import numpy as np
from datetime import datetime, timedelta, date
from flightsModified import Flight, Itinerary, Passenger, Booking
import random

flight_counter = 1  # global to auto-generate flight numbers

# Generate Flight Number
def generate_flight_number():
    global flight_counter
    number = f"FL{flight_counter:03d}"
    flight_counter += 1
    return number

# DJIKSTRA'S ALGORITHM
def dijkstra(matrix, start):
    """
    Dijkstra's algorithm to find shortest paths in a weighted adjacency matrix.
    matrix: np.array adjacency matrix with np.inf for no connection
    start: index of the starting airport
    """
    n = matrix.shape[0]
    visited = [False] * n
    dist = [np.inf] * n
    prev = [None] * n

    dist[start] = 0

    for _ in range(n):
        # Pick the unvisited node with the smallest distance
        min_dist = np.inf
        u = None
        for i in range(n):
            if not visited[i] and dist[i] < min_dist:
                min_dist = dist[i]
                u = i

        if u is None:  # Remaining nodes are unreachable
            break

        visited[u] = True

        # Relax edges
        for v in range(n):
            if matrix[u][v] != np.inf and not visited[v]:
                alt = dist[u] + matrix[u][v]
                if alt < dist[v]:
                    dist[v] = alt
                    prev[v] = u

    return dist, prev

# Reconstruct path from parent array
def reconstruct_path(prev, start, end):
    """
    Reconstruct shortest path from start to end using parent array.
    """
    path = []
    at = end
    while at is not None:
        path.insert(0, at)
        at = prev[at]
    if path[0] == start:
        return path
    return []  # No path

# Generate Full Matrix from CSV-like text file
def generateFullMatrix(fileName, destinations):
    """
    Generate a full adjacency matrix of dictionaries with all flight data
    from the custom 'CSV-like' file.
    
    Each entry full_matrix[i][j] is either:
      None (no route), or
      dict with keys:
        type, distance, time, base_cost, wait_time, airport_fee,
        tax, customs_time, total_time, discount, total_cost
    """
    # Column order based on your data structure
    keys = [
        "type", "distance", "time", "base_cost", "wait_time", "airport_fee",
        "tax", "customs_time", "total_time", "discount", "total_cost"
    ]

    # Load raw text
    with open(fileName, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    n = len(destinations)
    full_matrix = [[None for _ in range(n)] for _ in range(n)]

    for i, line in enumerate(lines):
        cells = line.split("\\")  # split per destination
        for j, cell in enumerate(cells):
            if cell == "0" or cell == "" or cell == "\\0":
                continue

            parts = cell.split(";")

            # pad with None if some columns missing
            while len(parts) < len(keys):
                parts.append(None)

            # Build dict with proper casting
            data = {}
            for k, key in enumerate(keys):
                val = parts[k]
                if val in (None, ""):  # empty or marker
                    data[key] = None
                else:
                    try:
                        # Cast numeric fields except 'type'
                        if key == "type":
                            data[key] = val
                        else:
                            data[key] = float(val)
                    except ValueError:
                        data[key] = val

            full_matrix[i][j] = data

    return full_matrix

# Generate Weight Matrix from CSV-like text file
def generateWeightMatrix(fileName, destinations, criteria="distance"):
    # Map criteria to the index in the split data
    criteria_index = {"distance": 1, "time": 8, "price": 10}
    if criteria not in criteria_index:
        raise ValueError("Criteria must be 'distance', 'time', or 'price'")
    idx = criteria_index[criteria]

    # Load raw text (not normal CSV, so read as text)
    with open(fileName, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    n = len(destinations)
    adj_matrix = np.full((n, n), np.inf)  # initialize with inf

    for i, line in enumerate(lines):
        cells = line.split("\\")  # split airports data by '\'
        for j, cell in enumerate(cells):
            if cell == "0" or cell == "":  # no route
                continue
            parts = cell.split(";")
            try:
                value = float(parts[idx])
                adj_matrix[i, j] = value
            except (IndexError, ValueError):
                continue  # in case of malformed data

    # Set diagonal = 0 (distance/time/price from airport to itself is 0)
    np.fill_diagonal(adj_matrix, 0)

    return adj_matrix

def ensure_datetime_with_random_hour(d: date) -> datetime:
    """
    If the datetime has hour=0 and minute=0 (i.e., only a date), 
    generate a random time between 6:00 and 22:00.
    """
    random_hour = random.randint(6, 22)      # random hour between 6am and 10pm
    random_minute = random.randint(0, 59)    # random minute
    return datetime(d.year, d.month, d.day, random_hour, random_minute)

# Book Route
def book_route(weight_matrix = None, full_matrix = None, destinations = None, start_idx = None, end_idx = None, departure_datetime = None, criteria = None):
    """
    weight_matrix: numeric weighted matrix (price/distance/time)
    full_matrix: original parsed adjacency with all data (lists of lists of dicts)
    destinations: list of (Country, City, AirportName)
    start_idx, end_idx: indices of origin and destination
    departure_datetime: datetime object
    """
    if full_matrix is None:
        full_matrix = generateFullMatrix('./aeroiberoMatrix.csv', destinations)

    if weight_matrix is None:
        weight_matrix = generateWeightMatrix('./aeroiberoMatrix.csv', destinations, criteria=criteria)
   
    # Assign a random hour and minute
    departure_datetime=departure_datetime = ensure_datetime_with_random_hour(departure_datetime)
        
    # 1. Run Dijkstra
    dist, prev = dijkstra(weight_matrix, start_idx)
    path = reconstruct_path(prev, start_idx, end_idx)
    if not path:
        raise ValueError("No route found between selected airports")

    flights = []
    current_departure = departure_datetime

    # 2. Build Flight objects for each hop in path
    for i in range(len(path) - 1):
        u, v = path[i], path[i+1]

        route_data = full_matrix[u][v]
        if not route_data:  # no route
            continue

        # flight details
        flight_type = route_data["type"]
        distance = route_data["distance"]
        flight_time = route_data["time"]
        base_cost = route_data["base_cost"]
        wait_time = route_data["wait_time"]
        airport_fee = route_data["airport_fee"]
        tax = route_data["tax"]
        customs_time = route_data["customs_time"]
        total_time = route_data["total_time"]
        discount = route_data["discount"]
        total_cost = route_data["total_cost"]

        #print('Flight type', flight_type)
        #print('Total cost', total_cost)
        #print('Discount', discount)

        origin = f"{destinations[u][1]} ({destinations[u][0]})"
        destination = f"{destinations[v][1]} ({destinations[v][0]})"

        # arrival = departure + flight duration
        arrival_time = current_departure + timedelta(minutes=int(total_time*60))

        flight = Flight(
            flight_number=generate_flight_number(),
            origin=origin,
            destination=destination,
            departure_time=current_departure,
            arrival_time=arrival_time,
            cost=base_cost,
            distance=distance,
            flight_type="National" if destination == "N" else "International",
            airport_fee=airport_fee,
            taxes=tax,
            customs_time=customs_time*60,   # convert hours to minutes
            wait_time=wait_time*60,         # convert hours to minutes
            discount=discount,
            only_flight_time=flight_time*60, # convert hours to minutes
            gate=1 if destination == "N" else random.randint(1, 3),  # random gate for international
            door=random.randint(1, 5)
        )
        flights.append(flight)

        # update for next leg
        current_departure = current_departure + timedelta(minutes=total_time*60)

    # 3. Build Itinerary
    itinerary = Itinerary(flights)


    return itinerary



#  ======== Main ========
# Internal varibales
destinations = [
    ('Middle Earth', 'La Comarca', 'Bilbo Baggins'),                #0
    ('Middle Earth', 'Rivendel', 'High Elves'),                     #1
    ('Middle Earth', 'Rohan', 'Green Horse'),                       #2    
    ('Middle Earth', 'Forest Kingdom', 'Woodland Elves'),           #3
    ('Middle Earth', 'Erebor', 'Durin'),                            #4
    ('Middle Earth', 'Gondor', 'Isildur'),                          #5
    ('Middle Earth', 'Moria', 'Khazad Dum'),                        #6 
    ('Middle Earth', 'Isengard', 'White Wizard'),                   #7
    ('Middle Earth', 'Mordor', 'Eye of Sauron'),                    #8
    ('Narnia', 'Narnia', 'Royal Lion'),                             #9
    ('Narnia', 'Telmar', 'Prince Caspian'),                         #10
    ('Narnia', 'Charn', 'White Witch'),                             #11
    ('Oz', 'Emerald City', 'Wizard of Oz'),                         #12 
    ('Oz', 'Winkie', 'Wicked Witch of the West'),                   #13
    ('Oz', 'Munchkin', 'Dorothy')                                   #14
]

"""
criteria = 'price'
full_matrix = generateFullMatrix('./aeroiberoMatrix.csv', destinations)
eight_matrix = generateWeightMatrix('./aeroiberoMatrix.csv', destinations, criteria=criteria)
# External variables for booking
departure = datetime(2025, 10, 2, 9, 0)  # Oct 2, 2025 at 09:00


itinerary = book_route(
    weight_matrix=None, full_matrix=None, destinations=destinations,
    start_idx=0,   # e.g. "La Comarca"
    end_idx=14,     # e.g. "Mordor"
    departure_datetime=departure,
    criteria=criteria
)

print(itinerary)


import json

# JSON outputs
print("\nBOOKING 1 JSON:")
print(json.dumps(itinerary.to_dict(), indent=4))  
"""
