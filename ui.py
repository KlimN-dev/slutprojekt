import tkinter as tk
import customtkinter as ctk
from hiss import elevator

class ElevatorSimulator(ctk.CTk, elevator):
    def __init__(self):
        super().__init__()
        self.title("Hiss-simulator")
        self.geometry("700x650")
        
        self.pendingactions = []
        self.current_floor = 0
        self.highest_floor = -1
        self.direction = "upp"
        
        #gui
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Vänster ram (Hiss-schaktet)
        self.canvas_frame = ctk.CTkFrame(self)
        self.canvas_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        
        self.canvas = tk.Canvas(self.canvas_frame, bg="#2b2b2b", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Höger ram (Kontroller)
        self.control_frame = ctk.CTkFrame(self)
        self.control_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        self.status_label = ctk.CTkLabel(self.control_frame, text="Status: Initierar...", font=("Arial", 16, "bold"))
        self.status_label.pack(pady=10)
        
        self.log_box = ctk.CTkTextbox(self.control_frame, height=150, width=300)
        self.log_box.pack(pady=10)
        
        ctk.CTkLabel(self.control_frame, text="Numpad (Inuti hissen)").pack(pady=(10, 0))
        
        # Numpad (0-10)
        self.numpad_frame = ctk.CTkFrame(self.control_frame, fg_color="transparent")
        self.numpad_frame.pack(pady=5)
        
        r, c = 0, 0
        for i in range(10, -1, -1):
            btn = ctk.CTkButton(self.numpad_frame, text=str(i), width=50, height=50,
                                command=lambda f=i: self.numpad_press(f))
            btn.grid(row=r, column=c, padx=5, pady=5)
            c += 1
            if c > 2:
                c = 0
                r += 1

        extra_btn = ctk.CTkButton(self.numpad_frame, text="list", width=50, height=50,
                                command=self.list_items)
        extra_btn.grid(row=r, column=c, padx=5, pady=5)

        self.continue_btn = ctk.CTkButton(self.control_frame, text="Fortsätt (Steg)",
                                          fg_color="#28a745", hover_color="#218838",
                                          command=self.step_simulation)
        self.continue_btn.pack(pady=20)
        
        #Initiera startvärden
        self.pendingactions.extend(self.generate_actions(3))
        self.update_highest_floor()
        self.log(f"Genererade start-åtgärder: {self.pendingactions}")
        
        self.draw_elevator()
        self.update_ui_state()
        self.update_highest_floor()
        self.draw_elevator()
        self.update_ui_state()

    def log(self, text):
        self.log_box.insert(tk.END, text + "\n")
        self.log_box.see(tk.END)

    def update_ui_state(self):
        self.status_label.configure(text=f"Våning: {self.current_floor} | Riktning: {self.direction.capitalize()}\n"
                                         f"Pending: {len(self.pendingactions)} åtgärd(er)")

    def floor_button_press(self, floor, direction):
        self.log(f"Yttre knapp tryckt: Våning {floor}, riktning {direction}")
        self.action = [floor , direction]
        self.pendingactions.append(self.action)

    def draw_elevator(self):
        self.canvas.delete("all")
        
        # Rit-inställningar
        floor_spacing = 45
        bottom_y = 520
        
        # Rita våningslinjer, text och upp/ned-knappar
        for i in range(11):
            y_pos = bottom_y - (i * floor_spacing)
            self.canvas.create_line(50, y_pos, 250, y_pos, fill="gray")
            self.canvas.create_text(30, y_pos, text=str(i), fill="white", font=("Arial", 12))

            # Up button (▲) — hidden for top floor
            if i < 10:
                up_btn = tk.Button(
                    self.canvas,
                    text="▲",
                    font=("Arial", 8, "bold"),
                    bg="#1f538d",
                    fg="white",
                    activebackground="#2a6db5",
                    activeforeground="white",
                    relief="flat",
                    padx=2, pady=1,
                    command=lambda f=i: self.floor_button_press(f, "upp")
                )
                self.canvas.create_window(270, y_pos - 11, window=up_btn, width=30, height=18)

            # Down button (▼) — hidden for ground floor
            if i > 0:
                down_btn = tk.Button(
                    self.canvas,
                    text="▼",
                    font=("Arial", 8, "bold"),
                    bg="#1f538d",
                    fg="white",
                    activebackground="#2a6db5",
                    activeforeground="white",
                    relief="flat",
                    padx=2, pady=1,
                    command=lambda f=i: self.floor_button_press(f, "ner")
                )
                self.canvas.create_window(270, y_pos + 11, window=down_btn, width=30, height=18)

        # Rita hissen (en blå box)
        hiss_x = 100
        hiss_y = bottom_y - (self.current_floor * floor_spacing)
        self.canvas.create_rectangle(hiss_x, hiss_y - 40, hiss_x + 60, hiss_y, fill="#1f538d", outline="white")


if __name__ == "__main__":
    app = ElevatorSimulator()
    app.mainloop()