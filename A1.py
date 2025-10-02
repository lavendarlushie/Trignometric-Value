import math

def calculate_t_value(angle_degree):
    angle_radian = math.radians(angle_degree)
    
    cosine = math.cos(angle_radian)
    sine = math.sin(angle_radian)
    tangent = math.tan(angle_radian)
    
    print(f"Angle: {angle_degree}°")
    print(f"Cosine: {cosine}")
    print(f"Sine: {sine}")
    print(f"Tangent: {tangent}")

angle = float(input("Enter angle in degrees: "))
calculate_t_value(angle)