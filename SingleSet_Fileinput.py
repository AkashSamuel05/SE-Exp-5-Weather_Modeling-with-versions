with open(r"C:\Users\ASUS\OneDrive\Desktop\Weather_Modeling\inputs_single.txt") as f:
    a, b, c, t = [float(x.strip()) for x in f.readlines()]

T = a * t**2 + b * t + c
print(f"Predicted temperature at t={t}: {T:.2f}°C")


