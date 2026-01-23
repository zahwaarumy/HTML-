from kivy.app import App
from kivy.uix.boxlayout import BoxLayout

class MyLayout(BoxLayout):
	pass

class zahwaarumyApp(App):
	def build(self):
		return MyLayout()

if __name__== "__main__":
	zahwaarumyApp().run()