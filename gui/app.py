import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from core.functions import Functions


class InterfaceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Montecarlo Area")
        self.root.geometry("800x600")
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        # --- Main frames ---
        left_frame = tk.Frame(root, background="#f0f0f0", width=220, height=600, padx=10, pady=10)
        left_frame.pack(side="left", fill="y")
        left_frame.pack_propagate(False)

        right_frame = tk.Frame(root, background="white", width=600, height=600)
        right_frame.pack(side="right", expand=True, fill="both")
        right_frame.pack_propagate(False)

        # --- Input section ---
        input_frame = tk.LabelFrame(left_frame, text="Input Parameters", bg="#f0f0f0", padx=8, pady=8)
        input_frame.pack(fill="x", pady=5)

        # Function 1
        tk.Label(input_frame, text="Function 1:", anchor="w", bg="#f0f0f0").pack(fill="x")
        self.entry_function1 = tk.Entry(input_frame, justify="center")
        self.entry_function1.pack(fill="x", pady=2)
        self.entry_function1.insert(0, "x")

        # Function 2 controls
        self.function2_frame = tk.Frame(input_frame, bg="#f0f0f0")
        self.function2_frame.pack(fill="x", pady=2)

        self.function2_label = tk.Label(self.function2_frame, text="Function 2:", anchor="w", bg="#f0f0f0")
        self.entry_function2 = tk.Entry(self.function2_frame, justify="center")
        self.entry_function2.insert(0, "")

        # Add/Remove buttons
        self.toggle_button = tk.Button(
            input_frame,
            text="+ Add Function 2",
            command=self.show_function2,
            bg="#2196F3", fg="white", font=("Segoe UI", 9, "bold")
        )
        self.toggle_button.pack(fill="x", pady=3)

        # Upper limit
        tk.Label(input_frame, text="Upper Limit:", anchor="w", bg="#f0f0f0").pack(fill="x")
        self.entry_upper = tk.Entry(input_frame, justify="center")
        self.entry_upper.pack(fill="x", pady=2)
        self.entry_upper.insert(0, "1")

        # Lower limit
        tk.Label(input_frame, text="Lower Limit:", anchor="w", bg="#f0f0f0").pack(fill="x")
        self.entry_lower = tk.Entry(input_frame, justify="center")
        self.entry_lower.pack(fill="x", pady=2)
        self.entry_lower.insert(0, "0")

        # Montecarlo points
        tk.Label(input_frame, text="Montecarlo points:", anchor="w", bg="#f0f0f0").pack(fill="x")
        self.entry_points = tk.Entry(input_frame, justify="center")
        self.entry_points.pack(fill="x", pady=2)
        self.entry_points.insert(0, "100")

        # --- Stats section ---
        stats_frame = tk.LabelFrame(left_frame, text="Statistics", bg="#f0f0f0", padx=8, pady=8)
        stats_frame.pack(fill="x", pady=5)

        self.stats_label = tk.Label(stats_frame, text="Real area: -\nMontecarlo area: -\nError: -", 
                                    background="white", justify="left", anchor="w", relief="sunken", padx=5, pady=5)
        self.stats_label.pack(fill="x")

        # --- Action section ---
        button_frame = tk.Frame(left_frame, bg="#f0f0f0")
        button_frame.pack(fill="x", pady=15)

        button_plot = tk.Button(
            button_frame,
            text="Plot",
            bg="#4CAF50", fg="white",
            activebackground="#45a049",
            font=("Segoe UI", 10, "bold"),
            relief="raised",
            command=lambda: self.function.plot_function(
                self.entry_function1.get(),
                self.entry_function2.get() if self.entry_function2.winfo_ismapped() else "",
                self.entry_lower.get(),
                self.entry_upper.get(),
                self.entry_points.get()
            )
        )
        button_plot.pack(fill="x")

        # --- Right Frame ---
        self.fig, self.ax = plt.subplots()
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(expand=True, fill="both")

        # Functions instance
        self.function = Functions(self.ax, self.canvas, self.stats_label)

    def show_function2(self):
        """Show Function 2 entry and change toggle button to '-'."""
        self.function2_label.pack(fill="x")
        self.entry_function2.pack(fill="x", pady=2)
        self.toggle_button.config(text="- Remove Function 2", command=self.hide_function2, bg="#f44336")

    def hide_function2(self):
        """Hide Function 2 entry and reset toggle button to '+'."""
        self.function2_label.pack_forget()
        self.entry_function2.pack_forget()
        self.entry_function2.delete(0, tk.END)
        self.toggle_button.config(text="+ Add Function 2", command=self.show_function2, bg="#2196F3")

    def on_close(self):
        self.root.destroy()
        self.root.quit()