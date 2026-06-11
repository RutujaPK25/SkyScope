# fetcher.py
# This file talks to the OpenSky API and gets live flight data above Pune

import requests

# Pune (Pimpri) coordinates
# We define a bounding box — a rectangle around Pune
# OpenSky will return all flights currently inside this box

LAT_MIN = 18.0   # south boundary
LAT_MAX = 18.8   # north boundary
LON_MIN = 73.6   # west boundary
LON_MAX = 74.4   # east boundary

def get_flights():
    """
    Calls the OpenSky API and returns a list of flights
    currently flying above Pune within our bounding box.
    """

    # This is the API URL — we pass our bounding box as parameters
    url = "https://opensky-network.org/api/states/all"

    # Parameters tell the API which area we want
    params = {
        "lamin": LAT_MIN,   # latitude minimum (south)
        "lamax": LAT_MAX,   # latitude maximum (north)
        "lomin": LON_MIN,   # longitude minimum (west)
        "lomax": LON_MAX    # longitude maximum (east)
    }

    print("Fetching flights above Pune...")

    # Make the API call
    response = requests.get(url, params=params, timeout=10)

    # Check if the call was successful
    # Status code 200 = success, anything else = problem
    if response.status_code != 200:
        print(f"API error: {response.status_code}")
        return []

    # Convert the response to JSON (Python dictionary)
    data = response.json()

    # If no flights found, return empty list
    if data["states"] is None:
        print("No flights found above Pune right now.")
        return []

    # Each flight is a list of values — let's give them proper names
    flights = []
    for state in data["states"]:
        flight = {
            "icao24":      state[0],   # unique aircraft ID
            "callsign":    state[1],   # flight number e.g. "AI302"
            "origin":      state[2],   # country of origin
            "longitude":   state[5],   # where it is (east-west)
            "latitude":    state[6],   # where it is (north-south)
            "altitude":    state[7],   # height in metres
            "velocity":    state[9],   # speed in m/s
            "heading":     state[10],  # direction in degrees (0=North)
            "on_ground":   state[8],   # True if on ground, False if flying
        }
        flights.append(flight)

    print(f"Found {len(flights)} flights above Pune!")
    return flights


# This block runs ONLY when you run this file directly
# It won't run when another file imports it
if __name__ == "__main__":
    flights = get_flights()

    # Print each flight nicely
    for f in flights:
        callsign  = f['callsign'].strip() if f['callsign'] else "Unknown"
        altitude  = f['altitude']
        velocity  = f['velocity']
        longitude = f['longitude']
        latitude  = f['latitude']

        print(f"✈️  {callsign} | Alt: {altitude}m | Speed: {velocity}m/s | Pos: {latitude},{longitude}")