from sqlite3 import IntegrityError

from kivy.app import App
from kivy.graphics.context_instructions import Color
from kivy.graphics.vertex_instructions import Line, Rectangle, Ellipse
from kivy.metrics import dp
from kivy.properties import StringProperty, BooleanProperty, NumericProperty, Clock
from kivy.uix.gridlayout import GridLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.anchorlayout import AnchorLayout


class WidgetsExample(GridLayout):
    #my_value = NumericProperty(50)
    my_text = StringProperty("Hello")
    count=0
    count_enabled = BooleanProperty(False)
    text_input_str=StringProperty("foo")


    def on_button_click(self):
        if self.count_enabled:
            print("Button clicked")
            self.count += 1
            self.my_text = str(self.count)

    def on_toggle_button_state(self,toggle_button):
        print("Toggling button state: "+toggle_button.state)
        if toggle_button.state == "normal":
            toggle_button.text = "off"
            #off
            self.count_enabled = False
        else:
            #on
            toggle_button.text = "on"
            self.count_enabled = True

    def on_switch_active(self,switch):
        print("Switch active: "+str(switch.active))

    # def on_slider_value(self,slider):
    #     #self.my_value = int(slider.value)
    #     print("Slider value: "+str(int(slider.value)))

    def on_text_validate(self,widget):
        self.text_input_str=widget.text




class StackLayoutExample(StackLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        #self.orientation="rl-bt"
        for i in range(0,100):
            #size=dp(100)+i*10
            size=dp(100)
            b=Button(text=str(i+1),size_hint=(None,None),size=(size,size) )
            self.add_widget(b)



# class GridLayoutExample(GridLayout):
#     pass




class AnchorLayoutExample(AnchorLayout):
    pass

class BoxLayoutExample(BoxLayout):
    pass
"""     def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.orientation="vertical"

        b1=Button(text="A")
        b2=Button(text="B")
        b3=Button(text="C")

        self.add_widget(b1)
        self.add_widget(b2)
        self.add_widget(b3)
 """
class MainWidget(Widget):
    pass

class TheLabApp(App):
    pass

class CanvasExample1(Widget):
    pass

class CanvasExample2(Widget):
    pass

class CanvasExample3(Widget):
    pass

class CanvasExample4(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas:
            Line(points=(100, 100, 400, 500), width=2)
            Color(0,1,0)
            Line(circle=(400, 200,80), width=2)
            Line(rectangle=(700,500,150,100), width=2)
            self.rect = Rectangle(pos=(700,200), size=(150,100))

    def on_botton_a_click(self):
        #print("Hola")
        x,y=self.rect.pos
        w,h=self.rect.size
        inc=dp(10)
        diff=self.width-(x+w)
        if diff<inc:
            inc=diff
        x += inc
        self.rect.pos = (x, y)

class CanvasExample5(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.ball_size = dp(50)
        self.vx = dp(3)
        self.vy = dp(4)
        with self.canvas:
            self.ball = Ellipse(pos=self.center, size=(self.ball_size,self.ball_size))
        Clock.schedule_interval(self.update,1/60)
    def on_size(self,*args):
        #print("size: "+str(self.width)+",  "+str(self.height))
        self.ball.pos = (self.center_x-self.ball_size/2, self.center_y-self.ball_size/2)
    def update(self, dt):
        #print("update")
        x, y = self.ball.pos
        w, h = self.ball.size
        diff = self.width - (x + w)
        diff2 = self.height - (y + h)
        if diff+w>self.width or diff < self.vx:
            self.vx= -self.vx
        if diff2+h>self.height or diff2 < self.vy:
            self.vy= -self.vy
        x += self.vx
        y += self.vy

        self.ball.pos = (x, y)

class CanvasExample6(Widget):
    pass

class CanvasExample7(BoxLayout):
    pass



TheLabApp().run()
