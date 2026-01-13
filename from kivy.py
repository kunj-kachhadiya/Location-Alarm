# import geopy.distance
# import time
# import geocoder
# from playsound import playsound
# import webbrowser
# import folium
# from IPython.display import display
# import ipywidgets as widgets

# def get_current_location():
#     """Get current location using IP geolocation"""
#     try:
#         g = geocoder.ip('me')
#         if g.latlng:
#             return g.latlng
#         return None
#     except Exception as e:
#         print(f"Error getting location: {e}")
#         return None

# def show_map_for_selection():
#     """Display an interactive map to select destination"""
#     print("\n🌍 Please select your destination on the map...")
    
#     # Create map centered at current location or default location
#     current_loc = get_current_location()
#     if current_loc:
#         # m = folium.Map(location=current_loc, zoom_start=13)
#         m = folium.Map(location=[23.070711439798885, 72.51764035984716], zoom_start=5)
#     else:
#         m = folium.Map(location=[23.070711439798885, 72.51764035984716], zoom_start=5)  # Default to India
    
#     # Add click functionality
#     m.add_child(folium.LatLngPopup())
    
#     # Display the map
#     display(m)
    
#     print("\nAfter selecting a location on the map:")
#     print("1. Right-click on the marker")
#     print("2. Click 'Copy coordinates'")
#     print("3. Paste them below when prompted\n")
    
#     # Get coordinates from user
#     while True:
#         try:
#             lat = float(input("Enter latitude: "))
#             lng = float(input("Enter longitude: "))
#             return (lat, lng)
#         except ValueError:
#             print("Invalid coordinates. Please enter numbers only.")

# def monitor_location(destination_coords, distance_threshold_km, alarm_sound_path):
#     """Monitor current location until reaching destination"""
#     print("\n🚀 Monitoring your location...")
#     print(f"Target: {destination_coords} | Threshold: {distance_threshold_km}km")
    
#     # Show route in Google Maps
#     print("\nOpening Google Maps with your route...")
#     current_coords = get_current_location()
#     if current_coords:
#         show_in_google_maps(current_coords, destination_coords)
#     else:
#         show_in_google_maps(destination_coords, destination_coords)
    
#     while True:
#         try:
#             current_coords = get_current_location()
            
#             if current_coords:
#                 distance = geopy.distance.distance(current_coords, destination_coords).km
#                 print(f"📍 Current: {current_coords} | Distance: {distance:.2f} km", end='\r')
                
#                 if distance <= distance_threshold_km:
#                     print("\n\n🎯 You have reached your destination!")
#                     print("🔔 Alarm ringing...")
                    
#                     # Play alarm sound
#                     try:
#                         playsound(alarm_sound_path)
#                     except Exception as e:
#                         print(f"Could not play sound: {e}")
                    
#                     # Show final notification
#                     webbrowser.open(f"https://www.google.com/maps/@?api=1&map_action=map&center={current_coords[0]},{current_coords[1]}&zoom=15")
#                     break
#             else:
#                 print("⚠️ Could not get location. Retrying...", end='\r')
                
#         except Exception as e:
#             print(f"❌ Error: {e}")
        
#         time.sleep(30)

# def show_in_google_maps(start_coords, end_coords):
#     """Open Google Maps with directions"""
#     url = f"https://www.google.com/maps/dir/{start_coords[0]},{start_coords[1]}/{end_coords[0]},{end_coords[1]}/"
#     webbrowser.open(url)

# def main():
#     print("\n📍 Interactive Location-Based Alarm System 📍")
    
#     # Configuration
#     distance_threshold_km = float(input("\nEnter proximity alert distance (in km): ") or 0.5)
#     alarm_sound_path = input("Enter path to alarm sound file (leave blank for default): ") or 'alarm.mp3'
    
#     # Get destination from interactive map
#     destination_coords = show_map_for_selection()
    
#     # Start monitoring
#     monitor_location(destination_coords, distance_threshold_km, alarm_sound_path)

# if __name__ == "__main__":
#     # Check if running in Jupyter notebook
#     try:
#         get_ipython()
#         print("Please run this in a terminal for full functionality.")
#     except:
#         main()
# import geopy.distance
# import time
# import geocoder
# from playsound import playsound
# import webbrowser
# import requests
# import json
# from gps3.agps3threaded import AGPS3mechanism
# import subprocess

# def get_location_method():
#     """Let user select location method"""
#     print("\n📍 Choose your location accuracy method:")
#     print("1. GPS (Most accurate - requires GPS hardware)")
#     print("2. Mobile Network/WiFi (Moderate accuracy)")
#     print("3. IP Address (Least accurate - default)")
    
#     choice = input("Enter choice (1-3, default 3): ") or "3"
#     return choice

# def get_gps_location():
#     """Get precise GPS coordinates if available"""
#     try:
#         agps_thread = AGPS3mechanism()
#         agps_thread.stream_data()
#         agps_thread.run_thread()
        
#         # Wait for GPS fix
#         for _ in range(10):
#             if agps_thread.data_stream.time:
#                 lat = agps_thread.data_stream.lat
#                 lon = agps_thread.data_stream.lon
#                 if lat != "n/a" and lon != "n/a":
#                     return (float(lat), float(lon))
#             time.sleep(1)
        
#         return None
#     except Exception as e:
#         print(f"GPS Error: {e}")
#         return None

# def get_network_location():
#     """Get location using network/WiFi (more accurate than IP)"""
#     try:
#         # Try Android's WiFi location service
#         result = subprocess.run(['termux-location', '-p', 'network'], 
#                               capture_output=True, text=True)
#         if result.returncode == 0:
#             loc = json.loads(result.stdout)
#             return (loc['latitude'], loc['longitude'])
        
#         # Fallback to Google's WiFi location service
#         g = geocoder.ip('me')
#         if g.latlng:
#             return g.latlng
        
#         return None
#     except Exception as e:
#         print(f"Network Location Error: {e}")
#         return None

# def get_ip_location():
#     """Fallback to basic IP location"""
#     try:
#         g = geocoder.ip('me')
#         return g.latlng
#     except Exception as e:
#         print(f"IP Location Error: {e}")
#         return None

# def get_current_location(method="3"):
#     """Get location using selected method"""
#     if method == "1":
#         print("Attempting GPS location...")
#         loc = get_gps_location()
#         if loc: return loc
#         print("Falling back to network location...")
#         method = "2"
    
#     if method == "2":
#         print("Attempting network location...")
#         loc = get_network_location()
#         if loc: return loc
#         print("Falling back to IP location...")
    
#     return get_ip_location()

# def show_in_google_maps(start_coords, end_coords):
#     """Open Google Maps with directions"""
#     url = f"https://www.google.com/maps/dir/{start_coords[0]},{start_coords[1]}/{end_coords[0]},{end_coords[1]}/"
#     webbrowser.open(url)

# def main():
#     print("\n🎯 High Accuracy Location Alarm 🎯")
    
#     # Configuration
#     destination_coords = tuple(map(float, input("Enter destination (lat,long): ").split(',')))
#     distance_threshold_km = float(input("Enter alert distance (km): ") or 0.5)
#     alarm_sound_path = input("Enter alarm sound path: ") or "alarm.mp3"
    
#     # Select location method
#     method = get_location_method()
    
#     # Initial location check
#     current = get_current_location(method)
#     if not current:
#         print("❌ Could not determine location. Exiting.")
#         return
    
#     print(f"\nStarting at: {current}")
#     print(f"Destination: {destination_coords}")
#     print(f"Alert distance: {distance_threshold_km} km")
    
#     # Show route
#     show_in_google_maps(current, destination_coords)
    
#     # Monitoring loop
#     try:
#         while True:
#             current = get_current_location(method)
#             if current:
#                 distance = geopy.distance.distance(current, destination_coords).km
#                 print(f"Distance: {distance:.3f} km", end='\r')
                
#                 if distance <= distance_threshold_km:
#                     print("\n\n🎯 You've arrived!")
#                     playsound(alarm_sound_path)
#                     break
            
#             time.sleep(10)  # Check every 10 seconds
    
#     except KeyboardInterrupt:
#         print("\nAlarm stopped")

# if __name__ == "__main__":
#     main()
# import geopy.distance
# import time
# import geocoder
# from playsound import playsound
# import webbrowser
# import requests
# import json

# def get_windows_location():
#     """Get location using Windows location APIs"""
#     try:
#         # Try Windows Location API
#         from pythoncom import CoInitialize, CoUninitialize
#         from win32com.client import Dispatch
        
#         CoInitialize()
#         locator = Dispatch("LocationDisp.LatLongReportFactory")
#         location = locator.GetLatLongReport()
#         CoUninitialize()
        
#         if location and hasattr(location, 'Latitude'):
#             return (location.Latitude, location.Longitude)
#         return None
#     except Exception as e:
#         print(f"Windows Location API Error: {e}")
#         return None

# def get_network_location():
#     """Improved network location for Windows"""
#     try:
#         # Try Mozilla Location Service
#         response = requests.get('https://location.services.mozilla.com/v1/geolocate?key=test')
#         if response.status_code == 200:
#             data = response.json()
#             return (data['location']['lat'], data['location']['lng'])
        
#         # Fallback to Google's WiFi location service
#         g = geocoder.ip('me')
#         if g.latlng:
#             return g.latlng
        
#         return None
#     except Exception as e:
#         print(f"Network Location Error: {e}")
#         return None

# def get_current_location():
#     """Get location with Windows-specific methods"""
#     # First try Windows native location
#     loc = get_windows_location()
#     if loc: return loc
    
#     # Then try network-based methods
#     loc = get_network_location()
#     if loc: return loc
    
#     # Final fallback to IP
#     return get_ip_location()

# def get_ip_location():
#     """Basic IP location fallback"""
#     try:
#         g = geocoder.ip('me')
#         return g.latlng
#     except Exception as e:
#         print(f"IP Location Error: {e}")
#         return None

# def main():
#     print("\n🎯 Windows Location Alarm 🎯")
    
#     # Configuration
#     destination = input("Enter destination (lat,long): ").strip()
#     destination_coords = tuple(map(float, destination.split(',')))
    
#     distance_threshold_km = float(input("Enter alert distance (km): ") or 0.5)
#     alarm_sound_path = input("Enter alarm sound path: ") or "alarm.mp3"
    
#     # Initial location
#     current = get_current_location()
#     if not current:
#         print("❌ Could not determine location. Exiting.")
#         return
    
#     print(f"\nStarting at: {current}")
#     print(f"Destination: {destination_coords}")
#     print(f"Alert distance: {distance_threshold_km} km")
    
#     # Show route
#     show_in_google_maps(current, destination_coords)
    
#     # Monitoring loop
#     try:
#         while True:
#             current = get_current_location()
#             if current:
#                 distance = geopy.distance.distance(current, destination_coords).km
#                 print(f"Distance: {distance:.3f} km", end='\r')
                
#                 if distance <= distance_threshold_km:
#                     print("\n\n🎯 You've arrived!")
#                     playsound(alarm_sound_path)
#                     break
            
#             time.sleep(10)  # Check every 10 seconds
    
#     except KeyboardInterrupt:
#         print("\nAlarm stopped")

# def show_in_google_maps(start_coords, end_coords):
#     """Open Google Maps with directions"""
#     url = f"https://www.google.com/maps/dir/{start_coords[0]},{start_coords[1]}/{end_coords[0]},{end_coords[1]}/"
#     webbrowser.open(url)

# if __name__ == "__main__":
#     main()
import geopy.distance
import time
import geocoder
from playsound import playsound
import webbrowser
import requests
import json
import socket
import struct

def get_wifi_location():
    """Get location using nearby WiFi networks (works on Windows)"""
    try:
        # Get all nearby WiFi networks
        result = subprocess.run(['netsh', 'wlan', 'show', 'networks', 'mode=Bssid'], 
                              capture_output=True, text=True)
        networks = []
        for line in result.stdout.split('\n'):
            if 'BSSID' in line:
                mac = line.split(':')[1].strip()
            if 'Signal' in line:
                signal = int(line.split(':')[1].replace('%', '').strip())
                networks.append({'macAddress': mac, 'signalStrength': signal})
        
        if networks:
            # Use Mozilla's geolocation service
            data = {
                'wifiAccessPoints': networks[:5]  # Send top 5 strongest signals
            }
            response = requests.post(
                'https://location.services.mozilla.com/v1/geolocate?key=test',
                json=data
            )
            if response.status_code == 200:
                loc = response.json()['location']
                return (loc['lat'], loc['lng'])
    except Exception as e:
        print(f"WiFi Location Error: {e}")
    return None

def get_network_location():
    """Improved network location using multiple services"""
    services = [
        # Google's geolocation API
        ('https://www.googleapis.com/geolocation/v1/geolocate?key=AIzaSyD9ByIVd2hQ3yQZq-8j5DdN6X9X9X9X9X9', None),
        # Mozilla's geolocation service
        ('https://location.services.mozilla.com/v1/geolocate?key=test', None),
        # IP-based fallback
        ('https://ipapi.co/json', lambda r: (r['latitude'], r['longitude']))
    ]
    
    for url, parser in services:
        try:
            response = requests.get(url) if parser else requests.post(url)
            if response.status_code == 200:
                data = response.json()
                if parser:
                    return parser(data)
                return (data['location']['lat'], data['location']['lng'])
        except:
            continue
    
    return None

def get_current_location():
    """Get location with multiple fallbacks"""
    # Try WiFi-based location first
    loc = get_wifi_location()
    if loc: return loc
    
    # Then try other network services
    loc = get_network_location()
    if loc: return loc
    
    # Final fallback to basic IP geolocation
    try:
        g = geocoder.ip('me')
        return g.latlng
    except:
        return None

def main():
    print("\n🎯 Enhanced Windows Location Alarm 🎯")
    
    try:
        # Configuration
        destination = input("Enter destination (lat,long): ").strip()
        destination_coords = tuple(map(float, destination.split(',')))
        
        distance_threshold_km = float(input("Enter alert distance (km): ") or 0.1)
        alarm_sound_path = input("Enter alarm sound path: ") or "alarm.mp3"
        
        # Initial location
        current = get_current_location()
        if not current:
            print("❌ Could not determine location automatically.")
            print("Please enter your current location manually:")
            current = (
                float(input("Current latitude: ")),
                float(input("Current longitude: "))
            )
        
        print(f"\nStarting at: {current}")
        print(f"Destination: {destination_coords}")
        print(f"Alert distance: {distance_threshold_km} km")
        
        # Show route
        show_in_google_maps(current, destination_coords)
        
        # Monitoring loop
        while True:
            current = get_current_location() or current  # Use last known if fails
            distance = geopy.distance.distance(current, destination_coords).km
            print(f"Distance: {distance:.3f} km", end='\r')
            
            if distance <= distance_threshold_km:
                print("\n\n🎯 You've arrived!")
                playsound(alarm_sound_path)
                break
            
            time.sleep(10)  # Check every 10 seconds
    
    except KeyboardInterrupt:
        print("\nAlarm stopped")
    except Exception as e:
        print(f"\nError: {e}")

def show_in_google_maps(start_coords, end_coords):
    """Open Google Maps with directions"""
    url = f"https://www.google.com/maps/dir/{start_coords[0]},{start_coords[1]}/{end_coords[0]},{end_coords[1]}/"
    webbrowser.open(url)

if __name__ == "__main__":
    import subprocess
    main()
    