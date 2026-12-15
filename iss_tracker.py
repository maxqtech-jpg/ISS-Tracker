# iss_tracker.py - where is the ISS right now?   (pip install skyfield)
from skyfield.api import load, wgs84

URL = 'https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE'
FILE = 'iss.tle'

# CelesTrak asks users not to re-download too often, so reuse the file for 2 hours
stale = not load.exists(FILE) or load.days_old(FILE) > 2 / 24
iss = load.tle_file(URL, filename=FILE, reload=stale)[0]

ts = load.timescale()
t = ts.now()
geo = iss.at(t)                              # ISS position at this moment
spot = wgs84.geographic_position_of(geo)     # lat / lon / altitude
lat, lon = spot.latitude.degrees, spot.longitude.degrees
speed = (geo.velocity.km_per_s ** 2).sum() ** 0.5

print(f"ISS position at {t.utc_strftime('%Y-%m-%d %H:%M:%S')} UTC")
print(f"  Latitude : {abs(lat):.4f}° {'N' if lat >= 0 else 'S'}")
print(f"  Longitude: {abs(lon):.4f}° {'E' if lon >= 0 else 'W'}")
print(f"  Altitude : {spot.elevation.km:.1f} km")
print(f"  Speed    : {speed:.2f} km/s ({speed * 3600:,.0f} km/h)")
print(f"  Map      : https://www.google.com/maps?q={lat:.4f},{lon:.4f}")
print(f"  (orbit data is {t - iss.epoch:.1f} days old)")