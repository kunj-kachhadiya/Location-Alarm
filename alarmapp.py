from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from geopy.distance import geodesic
import geocoder
from kivy.lang import Builder

KV = '''
<AlarmLayout>:
    orientation: 'vertical'
    padding: 20
    spacing: 10

    Label:
        id: status
        text: "Waiting for location..."
        font_size: 20
        halign: 'center'
        valign: 'middle'
'''

Builder.load_string(KV)

class AlarmLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.destination = (23.0258, 72.5873)  # Example: Mumbai
        self.alarm_triggered = False
        Clock.schedule_interval(self.check_location, 10)  # Check every 30 seconds

    def check_location(self, dt):
        g = geocoder.ip('me')
        current_coords = g.latlng

        if current_coords:
            distance = geodesic(current_coords, self.destination).km
            self.ids.status.text = f"📍 You are at: {current_coords}\n🎯 Distance to destination: {distance:.2f} km"

            if distance <= 0 and not self.alarm_triggered:
                self.alarm_triggered = True
                sound = SoundLoader.load('Imagine Dragons - Believer (Fairlane Remix).mp3')
                if sound:
                    sound.play()
                self.ids.status.text += "\n🔔 Alarm Triggered!"
        else:
            self.ids.status.text = "⚠️ Unable to get location. Check your internet."

class AlarmApp(App):
    def build(self):
        return AlarmLayout()

if __name__ == '__main__':
    AlarmApp().run()
