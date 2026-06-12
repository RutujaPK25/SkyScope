# map_generator.py
# This file takes flight data and plots it on an interactive map

import folium

# Pune city center coordinates
PUNE_LAT = 18.5204
PUNE_LON = 73.8567

def create_map(flights):
    """
    Takes a list of flight dictionaries from fetcher.py
    and returns an interactive Folium map with all flights plotted.
    """

    # Create a base map centered on Pune
    # zoom_start=9 means medium zoom — you can see the whole city
    flight_map = folium.Map(
        location=[PUNE_LAT, PUNE_LON],
        zoom_start=9
    )

    # Add a marker for Pune city center so we know where we are
    folium.Marker(
        location=[PUNE_LAT, PUNE_LON],
        popup="📍 You are here — Pune",
        icon=folium.Icon(color="red", icon="home")
    ).add_to(flight_map)

    # Draw a circle showing our 100km search radius
    folium.Circle(
        location=[PUNE_LAT, PUNE_LON],
        radius=100000,        # radius in metres (100km)
        color="blue",
        fill=True,
        fill_opacity=0.05,    # very light fill so map is still visible
        popup="Search radius: 100km"
    ).add_to(flight_map)

    # If no flights found, return the empty map
    if not flights:
        return flight_map

    # Plot each flight on the map
    for flight in flights:

        # Skip flights with no position data
        if flight["latitude"] is None or flight["longitude"] is None:
            continue

        # Clean up the callsign (remove extra spaces)
        callsign = flight["callsign"].strip() if flight["callsign"] else "Unknown"

        # Convert altitude from metres to feet (more commonly used in aviation)
        altitude_m   = flight["altitude"] or 0
        altitude_ft  = round(altitude_m * 3.28084)

        # Convert speed from m/s to km/h
        speed_ms  = flight["velocity"] or 0
        speed_kmh = round(speed_ms * 3.6)

        # Get heading direction as compass (N, NE, E etc.)
        heading = flight["heading"] or 0
        compass = get_compass(heading)

        # Build the popup text — shown when you click the plane icon
        popup_text = f"""
        <b>✈️ {callsign}</b><br>
        <b>Origin Country:</b> {flight['origin']}<br>
        <b>Altitude:</b> {altitude_ft} ft ({altitude_m} m)<br>
        <b>Speed:</b> {speed_kmh} km/h<br>
        <b>Heading:</b> {heading}° {compass}<br>
        <b>Status:</b> {'On Ground' if flight['on_ground'] else 'In Air'}<br>
        <b>ICAO24:</b> {flight['icao24']}
        """

        # Add the plane marker to the map
        folium.Marker(
            location=[flight["latitude"], flight["longitude"]],
            popup=folium.Popup(popup_text, max_width=250),
            tooltip=f"✈️ {callsign}",   # shown on hover
            icon=folium.Icon(
                color="blue" if not flight["on_ground"] else "gray",
                icon="plane",
                prefix="fa"             # uses Font Awesome icons
            )
        ).add_to(flight_map)

    return flight_map


def get_compass(degrees):
    """
    Converts a heading in degrees to a compass direction.
    Example: 90 degrees = East
    """
    directions = [
        "N", "NE", "E", "SE",
        "S", "SW", "W", "NW", "N"
    ]
    # Divide 360 degrees into 8 sections of 45 degrees each
    index = round(degrees / 45) % 8
    return directions[index]


def save_map(flights, filename="data/flights_map.html"):
    """
    Creates the map and saves it as an HTML file.
    You can open this file in any browser.
    """
    flight_map = create_map(flights)
    flight_map.save(filename)
    print(f"Map saved to {filename}")
    print("Open data/flights_map.html in your browser to see the map!")
    return filename


# Run this file directly to test it
if __name__ == "__main__":
    # Import our fetcher to get live flights
    from fetcher import get_flights

    print("Fetching live flights...")
    flights = get_flights()

    print(f"Plotting {len(flights)} flights on map...")
    save_map(flights)