from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
import time

class GhostsUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=10, **kwargs)
        self.running = False
        self.start = 0

        self.btn = Button(text="OFF", font_size=40, background_color=(0, 0.8, 0.3, 1))
        self.btn.bind(on_press=self.toggle)
        self.add_widget(self.btn)

        self.timer = Label(text="00:00:00", font_size=24)
        self.add_widget(self.timer)

        self.logs = TextInput(readonly=True, multiline=True, font_size=12)
        self.add_widget(self.logs)

        Clock.schedule_interval(self.tick, 1)

    def log(self, msg):
        self.logs.text += f"[{time.strftime('%H:%M:%S')}] {msg}\n"

    def tick(self, dt):
        if self.running:
            e = int(time.time() - self.start)
            self.timer.text = f"{e//3600:02d}:{(e%3600)//60:02d}:{e%60:02d}"

    def toggle(self, *a):
        if not self.running:
            self.running = True
            self.start = time.time()
            self.btn.text = "ON"
            self.btn.background_color = (0.8, 0, 0, 1)
            self.log("Tunnel démarré (simulation)")
        else:
            self.running = False
            self.btn.text = "OFF"
            self.btn.background_color = (0, 0.8, 0.3, 1)
            self.log("Tunnel arrêté")

class GhostsApp(App):
    def build(self):
        return GhostsUI()

if __name__ == "__main__":
    GhostsApp().run()
