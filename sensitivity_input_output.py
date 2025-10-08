from manim import *

class Sensitivity(MovingCameraScene):
    def construct(self):
        # --- Axes setup ---
        axes = Axes(
            x_range=[0, 1, 0.1],
            y_range=[0, 1, 0.1],
            x_length=6,
            y_length=6,
            axis_config={"include_numbers": True},
            tips=False
        ).to_corner(DL)
        self.camera.frame.move_to(axes.get_center())
        self.play(self.camera.frame.animate.scale(4), run_time=1)
        labels = axes.get_axis_labels(Text("Input"), Text("Output"))
        self.play(Create(axes), Write(labels))

        

        sensitivity = ValueTracker(1)

        def get_curve():
            s = sensitivity.get_value()
            return axes.plot(lambda x: min(1, s * x), color=BLUE, use_smoothing=False)

        curve = always_redraw(get_curve)

        label = always_redraw(
            lambda: Text(f"Sensitivity = {sensitivity.get_value():.2f}")
            .scale(0.6)
            .next_to(axes, UR, buff=0.5)
        )

        self.play(Create(curve), Write(label))

        # --- Animate sensitivity continuously ---
        self.play(
            sensitivity.animate.set_value(1.64),
            run_time=6,
            rate_func=smooth
        )
        self.wait(6)
        # --- After animation ends: dot + final output ---
        input_value = 0.5
        final_output = min(1, sensitivity.get_value() * input_value)

        dot = Dot(point=axes.c2p(input_value, final_output), color=YELLOW).scale(1.2)
        output_text = Text(f"Output = {final_output:.2f}", color=YELLOW).scale(0.7)
        output_text.next_to(axes, RIGHT, buff=0.8).shift(UP * 0.5)

        self.play(
            FadeIn(dot, scale=0.5),
            Write(output_text),
            run_time=0.8
        )

        # Glow pulse
        glow = Circle(radius=0.15, color=YELLOW, stroke_width=3).move_to(dot)
        self.play(
            glow.animate.scale(1.8).set_opacity(0),
            run_time=1.5,
            rate_func=there_and_back
        )

        self.play(FadeOut(glow), FadeOut(label))
        self.wait(10)