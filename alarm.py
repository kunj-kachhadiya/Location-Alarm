import geopy.distance
import time
import geocoder
from playsound import playsound

# -----------------------------
# Set your destination location
# -----------------------------
# Example: Gateway of India, Mumbai
destination_coords = (23.0258, 72.5873)

# Distance threshold in kilometers
distance_threshold_km = 0.5

print("Location-Based Alarm Started!")
print(f"Target location: {destination_coords}")
print("Checking your current location every 30 seconds...\n")

while True:
    try:
        # Get your current location using IP
        g = geocoder.ip('me')
        current_coords = g.latlng

        if current_coords:
            distance = geopy.distance.distance(current_coords, destination_coords).km
            print(f"📍 Current location: {current_coords} | Distance to target: {distance:.2f} km")

            if distance <= distance_threshold_km:
                print("\n🎯 You have reached your destination!")
                print("🔔 Alarm ringing... Wake up!")
                playsound('Imagine Dragons - Believer (Fairlane Remix).mp3')
                break
        else:
            print("⚠️ Could not get location. Retrying...")

    except Exception as e:
        print(f"❌ Error: {e}")

    time.sleep(30)
