from manim import *

class HelloWorld(Scene):
    def construct(self):
        # Create a simple text object
        text = Text("Hello World")
        
        # Display the text on the screen
        self.play(Write(text))
        
        # Wait for a moment before ending the scene
        self.wait(2)