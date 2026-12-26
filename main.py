from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.1, 0.15, 0.25, 1)

class PixLabApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

        self.title_label = Label(
            text="Welcome to Developer Ghadab Ibn Houran's Apps",
            font_size='20sp',
            halign='center',
            valign='middle'
        )
        self.title_label.bind(size=self.title_label.setter('text_size'))

        btn = Button(
            text="Start PixLab",
            size_hint=(1, 0.25),
            background_color=(0.2, 0.6, 0.9, 1),
            font_size='18sp'
        )
        btn.bind(on_press=self.on_button_click)

        layout.add_widget(self.title_label)
        layout.add_widget(btn)
        return layout

    def on_button_click(self, instance):
        self.title_label.text = "PixLab is Ready!"

if __name__ == '__main__':
    PixLabApp().run()

