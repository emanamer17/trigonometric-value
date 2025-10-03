import math
def trig_functions(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    sine_val = math.sin(angle_radians)
    cosine_val = math.cos(angle_radians)
    tangent_val = math.tan(angle_radians)
    print(f"Angle: {angle_degrees}°")
    print(f"Sine: {sine_val}")
    print(f"Cosine: {cosine_val}")
    print(f"Tangent: {tangent_val}")
trig_functions(45)
trig_functions(90)
