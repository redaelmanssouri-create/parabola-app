# Parabola kalkulatzaile erraza - Euskara (Móvil)
import numpy as np
import matplotlib.pyplot as plt

print("=== Parabola kalkulatzaile Euskera ===")

# --- SARTU ZENBAKIAK ---
Ex = float(input("Sartu Erpina X (Ex): "))
Ey = float(input("Sartu Erpina Y (Ey): "))

Fx = float(input("Sartu Foku X (Fx): "))
Fy = float(input("Sartu Foku Y (Fy): "))

Px = float(input("Sartu puntua P X (Px): "))
Py = float(input("Sartu puntua P Y (Py): "))

Qx = float(input("Sartu puntua Q X (Qx): "))
Qy = float(input("Sartu puntua Q Y (Qy): "))

Rx = float(input("Sartu puntua R X (Rx): "))
Ry = float(input("Sartu puntua R Y (Ry): "))

# --- KALKULUAK ---
Vx, Vy = Ex, Ey
print(f"\nErpina: ({Vx}, {Vy})")

# Parabola mota
if Fx == Ex:
    mota = "bertikala"
else:
    mota = "horizontal"

print("Parabola mota:", mota)

# Foku eta Erpinaren arteko distantzia
if mota == "bertikala":
    p = Fy - Ey
    Z = Ey - p
    print(f"p balioa: {p}")
    print(f"Direktriza: y = {Z}")

    # Y-ra oinarritutako puntuak
    y_vals = np.linspace(Ey - abs(p)*3, Ey + abs(p)*3, 500)
    x_vals_right = Vx + np.sqrt(4*p*(y_vals - Vy))
    x_vals_left = Vx - np.sqrt(4*p*(y_vals - Vy))

    x_vals_plot = np.concatenate((x_vals_left, x_vals_right))
    y_vals_plot = np.concatenate((y_vals, y_vals))

else:
    p = Fx - Ex
    Z = Ex - p
    print(f"p balioa: {p}")
    print(f"Direktriza: x = {Z}")

    # X-ra oinarritutako puntuak
    x_vals = np.linspace(Ex - abs(p)*3, Ex + abs(p)*3, 500)
    y_vals_up = Vy + np.sqrt(4*p*(x_vals - Vx))
    y_vals_down = Vy - np.sqrt(4*p*(x_vals - Vx))

    x_vals_plot = np.concatenate((x_vals, x_vals))
    y_vals_plot = np.concatenate((y_vals_up, y_vals_down))

# --- MARRAZTU GRAFIKOA ---
plt.figure(figsize=(6, 6))
plt.plot(x_vals_plot, y_vals_plot, 'b', label="Parabola")

# Directriza
if mota == "bertikala":
    plt.axhline(y=Z, color='orange', linestyle='--', label="Direktriza")
else:
    plt.axvline(x=Z, color='orange', linestyle='--', label="Direktriza")

# Puntuen marrazkia
plt.scatter([Px, Qx, Rx], [Py, Qy, Ry], color='red', label="P, Q, R puntuak")
plt.scatter([Vx], [Vy], color='green', label="Erpina")
plt.scatter([Fx], [Fy], color='magenta', label="Foku")

plt.title("Parabola eta Puntuen Grafikoa")
plt.xlabel("X ardatza")
plt.ylabel("Y ardatza")
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.show()