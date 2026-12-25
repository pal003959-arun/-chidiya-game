from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.floatlayout import FloatLayout
from kivy.graphics import Color, Rectangle, Ellipse, Triangle
from kivy.clock import Clock
from kivy.core.window import Window
import random

Window.size = (400, 700)

class Game(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score_label = None
        self.shuru()
        Clock.schedule_interval(self.chalo, 1 / 60)

    def shuru(self):
        self.chidiya_y = 350
        self.speed_y = 0
        self.score = 0
        self.game_chalu = True
        self.khambe = [{"x": 400, "gap": random.randint(200, 500),
                        "par": False}]

    def on_touch_down(self, touch):
        if self.game_chalu:
            self.speed_y = 380
        else:
            self.shuru()
        return True

    def chalo(self, dt):
        if self.game_chalu:
            self.speed_y -= 1100 * dt
            self.chidiya_y += self.speed_y * dt

            if self.chidiya_y < 0 or self.chidiya_y > 670:
                self.game_chalu = False

            for k in self.khambe[:]:
                k["x"] -= 180 * dt

                if not k["par"] and k["x"] + 60 < 70:
                    k["par"] = True
                    self.score += 1

                if 100 > k["x"] and 70 < k["x"] + 60:
                    if (self.chidiya_y < k["gap"] - 85 or
                            self.chidiya_y + 30 > k["gap"] + 85):
                        self.game_chalu = False

                if k["x"] < -60:
                    self.khambe.remove(k)

            if self.khambe and self.khambe[-1]["x"] < 180:
                self.khambe.append(
                    {"x": 400, "gap": random.randint(200, 500),
                     "par": False})

        self.banao()

    def banao(self):
        self.canvas.clear()
        with self.canvas:
            Color(0.53, 0.81, 0.92, 1)
            Rectangle(pos=(0, 0), size=(400, 700))

            Color(0, 0.6, 0, 1)
            for k in self.khambe:
                Rectangle(pos=(k["x"], k["gap"] + 85),
                          size=(60, 700 - k["gap"] - 85))
                Rectangle(pos=(k["x"], 0),
                          size=(60, k["gap"] - 85))

            y = self.chidiya_y
            Color(1, 0.55, 0, 1)
            Triangle(points=[72, y + 15, 52, y + 25, 55, y + 5])
            Color(1, 1, 0, 1)
            Ellipse(pos=(65, y), size=(40, 32))
            Color(1, 0.55, 0, 1)
            if self.speed_y > 0:
                Ellipse(pos=(72, y + 18), size=(24, 16))
            else:
                Ellipse(pos=(72, y - 2), size=(24, 16))
            Triangle(points=[103, y + 10, 120, y + 16, 103, y + 22])
            Color(0, 0, 0, 1)
            Ellipse(pos=(94, y + 18), size=(7, 7))

        if self.score_label:
            if self.game_chalu:
                self.score_label.text = f"Score: {self.score}"
            else:
                self.score_label.text = (f"Takra gayi! Score: {self.score}\n"
                                         "Phir khelne ko screen dabao")

class ChidiyaApp(App):
    def build(self):
        layout = FloatLayout()
        game = Game()
        label = Label(text="Score: 0", font_size=28,
                      color=(0, 0, 0, 1),
                      pos_hint={"center_x": 0.5, "top": 1},
                      size_hint=(1, 0.1))
        game.score_label = label
        layout.add_widget(game)
        layout.add_widget(label)
        return layout

ChidiyaApp().run()
