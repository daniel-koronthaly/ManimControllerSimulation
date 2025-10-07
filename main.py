from manim import *

class SensitivityAnimation(Scene):
    def create_button(self, inner_shape, color=WHITE, outline_color=WHITE, scale=1):
        outline = Circle(radius=1).set_color(outline_color)
        shape = inner_shape.set_color(color)
        outline.scale(scale)
        shape.scale(scale * 0.5)
        shape.move_to(outline.get_center())
        return VGroup(outline, shape)
    
    def press_button(self, button, color=YELLOW, scale_down=0.8, run_time=0.1):
        glow = Circle(radius=button[0].get_width()/2, color=color, stroke_width=3)
        glow.move_to(button.get_center())
        glow.set_opacity(0.7)
        self.add(glow)
        self.play(
            button.animate.scale(scale_down),
            glow.animate.scale(1.2).set_opacity(0),
            run_time=run_time,
            rate_func=there_and_back
        )
        self.remove(glow)
    
    def construct(self):
        # Analog Stick
        outer = Circle(radius=0.8, color=BLUE_A)
        inner = Circle(radius=0.4, color=BLUE)
        outer.set_fill(BLUE_B, opacity=0.2)
        inner.set_fill(BLUE_D, opacity=1)
        analog_stick = VGroup(outer, inner)
        analog_stick.shift(LEFT*1.2)

        # Face Buttons, using Playstation convention
        button_size = 0.3
        triangle_btn = self.create_button(Triangle(), color="#3ee3a1", outline_color=WHITE, scale=button_size)
        square_btn = self.create_button(Square(), color=MAROON_B, outline_color=WHITE, scale=button_size)
        circle_btn = self.create_button(Circle(), color=RED, outline_color=WHITE, scale=button_size)
        cross_btn = self.create_button(Cross(), color=BLUE, outline_color=WHITE, scale=button_size)

        triangle_btn.move_to(UP * 0.6)
        square_btn.move_to(LEFT * 0.6)
        circle_btn.move_to(RIGHT * 0.6)
        cross_btn.move_to(DOWN * 0.6)

        # Face Buttons Group
        buttons = VGroup(triangle_btn, square_btn, circle_btn, cross_btn)
        buttons.shift(RIGHT*1.2)


        self.play(Create(analog_stick))
        self.play(Create(buttons))
        self.wait()
        controller = VGroup(analog_stick, buttons)

        x_val = ValueTracker(0)
        y_val = ValueTracker(0)

        # Movement mode flag
        circular_motion = ValueTracker(0)  # 0 = straight line, 1 = circular

        # Optional angle tracker for circular movement
        angle = ValueTracker(np.pi/2) 

        # Function to update inner circle position. 
        # Use bounds [-1, 1] for x and y
        def update_inner(inner_circle):
            if circular_motion.get_value() == 0:
                # Straight-line movement
                inner_circle.move_to(
                    outer.get_center() + np.array([x_val.get_value(), y_val.get_value(), 0]) * (outer.radius * 0.6)
                )
            else:
                # Circular movement along circumference
                r = outer.radius * 0.6
                theta = angle.get_value()
                x = np.cos(theta)
                y = np.sin(theta)
                inner_circle.move_to(
                    outer.get_center() + np.array([x*r, y*r, 0])
                )
                x_val.set_value(x)
                y_val.set_value(y)
        inner.add_updater(update_inner)

        # Move analog stick to the bottom, press cross twice, then move analog stick to the top
        self.play(y_val.animate.set_value(-1), run_time=0.1, rate_func=rush_into)
        self.press_button(cross_btn)
        self.press_button(cross_btn)
        self.play(y_val.animate.set_value(1), run_time=0.1, rate_func=rush_from)

        self.wait(8)
        self.play(FadeOut(buttons))

        circular_motion.set_value(1)
        self.wait(6)

        x_label = Text("Horizontal Input:").scale(0.2).shift(RIGHT*0.6)
        x_number = always_redraw(
            lambda: DecimalNumber(x_val.get_value(), num_decimal_places=4)
            .scale(0.3)
            .next_to(x_label, RIGHT * 1.1, aligned_edge=RIGHT)
        )

        def compute_color(val):
            threshold = 0.7071  # value at which it is fully red
            if val <= threshold:
                return RED
            else:
                # interpolate white -> red for values above threshold
                t = (1 - val) / (1 - threshold)  # t=0 at val=1, t=1 at val=threshold
                t = max(0, min(1, t))  # clamp to [0,1]
                return interpolate_color(WHITE, RED, t)
            
        y_label = Text("Vertical Input:").scale(0.2).next_to(x_label, DOWN, aligned_edge=LEFT)
        y_number = always_redraw(
            lambda: DecimalNumber(y_val.get_value(), num_decimal_places=4)
            .scale(0.3)
            .next_to(y_label, RIGHT * 1.1, aligned_edge=RIGHT)
            .set_color(compute_color(y_val.get_value()))
        )
        
        labels = VGroup(x_label, x_number, y_label, y_number)
        self.play(Create(labels))
        self.wait()
        self.play(angle.animate.set_value(PI/4), run_time=7, rate_func=smooth)

        self.wait(10)

        stick_vector = always_redraw(lambda: Line(
            outer.get_center(), inner.get_center(), color=YELLOW, stroke_width=2
        ))

        angle_arc = always_redraw(lambda: Arc(
            radius=outer.radius * 0.3,  # smaller radius, relative to outer circle
            start_angle=0,               # from +x axis
            angle=angle.get_value(),     # sweep to current stick angle
            color=RED,
            stroke_width=3
        ).shift(outer.get_center()))     # shift to center of stick

        # Theta label
        theta_static = MathTex(r"\theta =").scale(0.6).next_to(x_label, UP)
        theta_label = always_redraw(
            lambda: DecimalNumber(
                np.degrees(angle.get_value()), num_decimal_places=0
            )
            .scale(0.6)
            .set_color(BLUE)
            .next_to(theta_static, RIGHT * 1.05, aligned_edge=RIGHT)
        )
        deg_symbol = MathTex(r"^\circ").scale(0.6).set_color(BLUE)
        deg_symbol.add_updater(
            lambda m: m.move_to(
                theta_label.get_right() + np.array([0.08, 0.1, 0])  # x and y offsets
            )
        )

        fade_vector = Line(outer.get_center(), inner.get_center(), color=YELLOW, stroke_width=2)
        fade_arc = Arc(radius=outer.radius*0.3, start_angle=0, angle=angle.get_value(), color=RED, stroke_width=3).shift(outer.get_center())
        fade_theta_static = MathTex(r"\theta =").scale(0.6).next_to(x_label, UP)
        fade_theta_label = DecimalNumber(
                np.degrees(angle.get_value()), num_decimal_places=0
            ).scale(0.6).set_color(BLUE).next_to(fade_theta_static, RIGHT * 1.05, aligned_edge=RIGHT)
        fade_deg_symbol = MathTex(r"^\circ").scale(0.6).set_color(BLUE)
        fade_deg_symbol.add_updater(
            lambda m: m.move_to(
                fade_theta_label.get_right() + np.array([0.08, 0.1, 0])
            )
        )

        placeholders = VGroup(fade_arc, fade_vector, fade_theta_static, fade_theta_label, fade_deg_symbol)

        # Group and fade in
        self.play(FadeIn(placeholders))
        self.add(angle_arc, stick_vector, theta_static, theta_label, deg_symbol)
        self.play(FadeOut(placeholders))

        # Animate theta changing
        self.play(angle.animate.set_value(-np.pi/2), run_time=4, rate_func=smooth)
        self.wait(7)