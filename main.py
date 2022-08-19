from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.lang import Builder
from kivy.core.window import Window


class Main(Screen):
    pass


class Login(Screen):
    pass


class Signup(Screen):
    pass


class Home(Screen):
    pass


class WindowManager(ScreenManager):
    pass


class Myapp(MDApp):
    def build(self):
        self.title = "JobsX"
        # self.theme_cls.theme_style = "Dark" # "Light"
        # self.theme_cls.primary_palette = "Yellow"
        # self.theme_cls.accent_palette = "DeepOrange"
        return Builder.load_file("main.kv")


Window.size = (400, 600)

if __name__ == "__main__":
    Myapp().run()
