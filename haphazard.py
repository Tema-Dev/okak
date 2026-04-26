from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

Window.clearcolor = (0.8, 0.8, 0.8, 1)

Window.size = (300, 600)

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super(MenuScreen, self).__init__(**kwargs)
        box = BoxLayout(orientation='vertical')
        label = Label(text='КАТЕГОРИИ', text_size=(150,50), halign='left')
        box.add_widget(label)

        box.add_widget(Label(text = 'Блюдо'))
        self.image1 = Image(source='food.png')
        box.add_widget(self.image1)

        box.add_widget(Label(text = 'Случайный звук'))
        self.image2 = Image(source='sound.png')
        box.add_widget(self.image2)

        box.add_widget(Label(text = 'Бросить кубик'))
        self.image3 = Image(source='kubik.png')
        box.add_widget(self.image3)

        self.add_widget(box)


sm = ScreenManager()
sm.add_widget(MenuScreen(name='menu'))

class Haphazard(App):
    def build(self):
        return sm


class MyApp(App):
    def build(self):
        return sm

Haphazard().run()
