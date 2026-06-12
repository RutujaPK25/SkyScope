# ✈️ SkyScope — Real-time Flight Tracker

A live flight tracking dashboard that shows every aircraft flying above Pune, India in real-time.

## 🔥 Features
- 📡 Live flight data from OpenSky Network API
- 🗺️ Interactive radar map with 100km search radius
- 📋 Flight details — callsign, altitude, speed, heading, country
- 📊 Summary metrics — total flights, in-air count, avg altitude, avg speed
- ⬇️ Export flight data as CSV
- 🔄 Auto-refresh every 30 seconds

## 🛠️ Tech Stack
- **Python** — core language
- **Streamlit** — web dashboard
- **Folium** — interactive maps
- **OpenSky Network API** — free real-time flight data
- **Pandas** — data processing

## 🚀 How to Run Locally

1. Clone the repo
   git clone https://github.com/RutujaPK25/SkyScope.git
   cd SkyScope

2. Create virtual environment
   py -m venv venv
   venv\Scripts\activate

3. Install dependencies
   pip install -r requirements.txt

4. Run the app
   streamlit run app.py

5. Open browser at `http://localhost:8501`

## 📡 Data Source
[OpenSky Network](https://opensky-network.org/) — free, real-time ADS-B flight data

## 👩‍💻 Built By
Rutuja — Data Engineer 
