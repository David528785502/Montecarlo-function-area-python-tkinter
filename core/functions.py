import numpy as np
from tkinter import messagebox
from sympy import symbols, sympify, integrate

x = symbols("x")

class Functions:
    def __init__(self, ax, canvas, stats_label):
        self.ax = ax
        self.canvas = canvas
        self.stats_label = stats_label

    def plot_function(self, function1_str, function2_str, lower_str, upper_str, points_str):
        try:

            # --- Validate mandatory function ---
            if function1_str.strip() == "":
                messagebox.showwarning("Input Error", "Please enter at least Function 1 before plotting.")
                return
            
            # Convert inputs
            f1_sym = sympify(function1_str)
            f2_sym = sympify(function2_str) if function2_str.strip() != "" else None
            lower = float(lower_str)
            upper = float(upper_str)
            N = int(points_str)

            # Define numeric functions
            f1 = lambda val: float(f1_sym.subs(x, val))
            if f2_sym:
                f2 = lambda val: float(f2_sym.subs(x, val))

            # Clear old plot
            self.ax.clear()

            # Function curves (slightly extended range for nicer plot)
            X = np.linspace(lower - 1, upper + 1, 400)
            Y1 = [f1(val) for val in X]
            self.ax.plot(X, Y1, label=f"$y={function1_str}$", color="blue")

            if f2_sym:
                Y2 = [f2(val) for val in X]
                self.ax.plot(X, Y2, label=f"$y={function2_str}$", color="green")

                # Exact area
                area = integrate(abs(f1_sym - f2_sym), (x, lower, upper))
                area = float(area.evalf())

                # --- Montecarlo classic ---
                # Compute bounds only in integration interval
                X_box = np.linspace(lower, upper, 400)
                Y1_box = [f1(val) for val in X_box]
                Y2_box = [f2(val) for val in X_box]

                Y_min = min(min(Y1_box), min(Y2_box))
                Y_max = max(max(Y1_box), max(Y2_box))

                # Generate random points
                X_rand = np.random.uniform(lower, upper, N)
                Y_rand = np.random.uniform(Y_min, Y_max, N)

                inside = []
                for xi, yi in zip(X_rand, Y_rand):
                    if (yi <= f1(xi) and yi >= f2(xi)) or (yi >= f1(xi) and yi <= f2(xi)):
                        inside.append(True)
                    else:
                        inside.append(False)

                inside = np.array(inside)

                approx_area = (upper - lower) * (Y_max - Y_min) * (np.sum(inside) / N)

                # Plot filled area
                X_fill = np.linspace(lower, upper, 400)
                Y1_fill = [f1(val) for val in X_fill]
                Y2_fill = [f2(val) for val in X_fill]
                self.ax.fill_between(X_fill, Y1_fill, Y2_fill, color="skyblue", alpha=0.5)

                self.ax.set_title("Area between curves")

            else:
                # Exact area
                area = integrate(f1_sym, (x, lower, upper))
                area = float(area.evalf())

                # --- Montecarlo classic ---
                # Compute bounds only in integration interval
                X_box = np.linspace(lower, upper, 400)
                Y1_box = [f1(val) for val in X_box]

                Y_min = min(0, min(Y1_box))  # include X-axis
                Y_max = max(0, max(Y1_box))

                # Generate random points
                X_rand = np.random.uniform(lower, upper, N)
                Y_rand = np.random.uniform(Y_min, Y_max, N)

                inside = []
                for xi, yi in zip(X_rand, Y_rand):
                    if 0 <= yi <= f1(xi) or 0 >= yi >= f1(xi):  # works even if function goes below 0
                        inside.append(True)
                    else:
                        inside.append(False)

                inside = np.array(inside)

                approx_area = (upper - lower) * (Y_max - Y_min) * (np.sum(inside) / N)

                # Plot filled area
                X_fill = np.linspace(lower, upper, 200)
                Y_fill = [f1(val) for val in X_fill]
                self.ax.fill_between(X_fill, Y_fill, color="skyblue", alpha=0.5)

                self.ax.set_title("Area under the curve")

            # --- Draw Montecarlo box ---
            self.ax.plot([lower, upper, upper, lower, lower],
                         [Y_min, Y_min, Y_max, Y_max, Y_min],
                         color="orange", linestyle="--", label="Montecarlo box")

            # Plot random points (inside = green, outside = red)
            self.ax.scatter(X_rand[inside], Y_rand[inside], color="green", s=10, alpha=0.6, label="Inside")
            self.ax.scatter(X_rand[~inside], Y_rand[~inside], color="red", s=10, alpha=0.6, label="Outside")

            # Error
            error_pct = abs((approx_area - area) / area) * 100 if area != 0 else 0

            # Update stats
            self.stats_label.config(
                text=(f"Real area: {area:.4f}\n"
                      f"Montecarlo area: {approx_area:.4f}\n"
                      f"Error: {error_pct:.2f}%")
            )

            # Axes
            self.ax.axhline(0, color="black", linewidth=0.8)
            self.ax.axvline(0, color="black", linewidth=0.8)

            self.ax.legend()
            self.canvas.draw()

        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{e}")