from manim import *

class SensitivitySolution(Scene):
    def construct(self):
        title = Text("Finding aerial sensitivity").scale(0.55)
        self.play(Write(title))
        self.wait(0.4)
        self.play(FadeOut(title))

        eq1_a = MathTex(r"s \cdot \cos\left(\frac{\pi}{4}\right) = 1").scale(0.5)
        eq1_or = MathTex(r"\text{or}").scale(0.4)
        eq1_b = MathTex(r"s \cdot \sin\left(\frac{\pi}{4}\right) = 1").scale(0.5)

        eq1 = VGroup(eq1_a, eq1_or, eq1_b).arrange(RIGHT, buff=0.3)

        self.play(FadeIn(eq1, shift=UP))
        self.wait(10)

        eq2_a = MathTex(r"s = \frac{1}{\cos\left(\frac{\pi}{4}\right)}").scale(0.6)
        eq2_b = MathTex(r"= \frac{1}{\sin\left(\frac{\pi}{4}\right)}").scale(0.6)
        eq2 = VGroup(eq2_a, eq2_b).arrange(RIGHT)
    
        self.play(FadeOut(eq1, shift=UP), FadeIn(eq2, shift=UP))
        self.wait(4)

        eq3 = MathTex(r"s = \frac{1}{(\frac{\sqrt{2}}{2})}").scale(0.78)
        self.play(FadeOut(eq2, shift=UP), FadeIn(eq3, shift=UP))
        self.wait(3)

        eq4 = MathTex(r"s =", r"\sqrt{2}", r"\approx", "1.414").scale(0.9)
        self.play(FadeOut(eq3, shift=UP), FadeIn(eq4, shift=UP))
        self.wait(2)

        # emphasize the exact result
        self.play(eq4[3].animate.set_color(YELLOW), Indicate(eq4[3], scale_factor=1.2))
        self.wait(7)
