import customtkinter as ctk
from logic import ItineraryGenerator
from file_manager import FileManager
from tkinter import messagebox, filedialog

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BG_COLOR = "#F4F5F8"        
CARD_COLOR = "#FFFFFF"      
TEXT_COLOR = "#111424"      
ACCENT_COLOR = "#1B1D2A"    
HOVER_COLOR = "#32364a"     

TITLE_FONT = ("Helvetica", 24, "bold")
LABEL_FONT = ("Helvetica", 13, "bold")
INPUT_FONT = ("Helvetica", 13)
BUTTON_FONT = ("Helvetica", 14, "bold")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Smart Vacation Planner - v2.0")
        self.geometry("500x700")
        self.configure(fg_color=BG_COLOR)
        self.current_itinerary = ""
        
        self.main_menu_frame = ctk.CTkFrame(self, fg_color=CARD_COLOR, corner_radius=20)
        self.itinerary_frame = ctk.CTkFrame(self, fg_color=CARD_COLOR, corner_radius=20)
        self.show_main_menu()

    def show_main_menu(self):
        self.itinerary_frame.pack_forget()
        self.main_menu_frame.pack(fill="both", expand=True, padx=30, pady=30)
        
        for widget in self.main_menu_frame.winfo_children():
            widget.destroy()

        ctk.CTkLabel(self.main_menu_frame, text="Plan Your Trip", font=TITLE_FONT, text_color=TEXT_COLOR).pack(pady=(30, 20))
        
        ctk.CTkLabel(self.main_menu_frame, text="Destination City", font=LABEL_FONT, text_color=TEXT_COLOR).pack(anchor="w", padx=40)
        self.city_dropdown = ctk.CTkOptionMenu(
            self.main_menu_frame, 
            values=["Riga", "Berlin", "Istanbul", "Vienna", "Warsaw"],
            width=350, height=40, font=INPUT_FONT, 
            fg_color="#F0F2F5", text_color=TEXT_COLOR, button_color="#E4E6EB", button_hover_color="#D8DADF"
        )
        self.city_dropdown.pack(pady=(5, 15))

        ctk.CTkLabel(self.main_menu_frame, text="Total Budget (€)", font=LABEL_FONT, text_color=TEXT_COLOR).pack(anchor="w", padx=40)
        self.budget_entry = ctk.CTkEntry(self.main_menu_frame, width=350, height=40, font=INPUT_FONT, border_color="#E4E6EB")
        self.budget_entry.pack(pady=(5, 15))

        ctk.CTkLabel(self.main_menu_frame, text="Trip Duration (Days)", font=LABEL_FONT, text_color=TEXT_COLOR).pack(anchor="w", padx=40)
        self.duration_entry = ctk.CTkEntry(self.main_menu_frame, width=350, height=40, font=INPUT_FONT, border_color="#E4E6EB")
        self.duration_entry.pack(pady=(5, 15))

        ctk.CTkLabel(self.main_menu_frame, text="Travel Style", font=LABEL_FONT, text_color=TEXT_COLOR).pack(anchor="w", padx=40)
        self.style_dropdown = ctk.CTkOptionMenu(
            self.main_menu_frame, 
            values=["Culture", "Nature", "Nightlife", "Shopping"], 
            width=350, height=40, font=INPUT_FONT,
            fg_color="#F0F2F5", text_color=TEXT_COLOR, button_color="#E4E6EB", button_hover_color="#D8DADF"
        )
        self.style_dropdown.pack(pady=(5, 30))

        self.generate_btn = ctk.CTkButton(
            self.main_menu_frame, 
            text="Generate Plan", 
            font=BUTTON_FONT,
            fg_color=ACCENT_COLOR, 
            hover_color=HOVER_COLOR, 
            corner_radius=20,
            width=200, height=45,
            command=self.handle_generate_button
        )
        self.generate_btn.pack(pady=5)

        self.error_label = ctk.CTkLabel(
            self.main_menu_frame, 
            text="", 
            text_color="#d9534f", 
            font=("Helvetica", 12, "bold")
        )
        self.error_label.pack(pady=5)

    def handle_generate_button(self):
        city = self.city_dropdown.get()
        budget_raw = self.budget_entry.get()
        duration_raw = self.duration_entry.get()
        style = self.style_dropdown.get()

        if not budget_raw or not duration_raw:
            self.error_label.configure(text="Error: All fields are required!")
            return

        try:
            budget = float(budget_raw)
            duration = int(duration_raw)
            
            self.gen = ItineraryGenerator(budget, duration, city, style)
            self.gen.fetch_weather()
            activities = self.gen.filter_activities()
            
            if not activities:
                self.error_label.configure(text="Error: Budget too low for this duration!")
                return
            
            self.error_label.configure(text="")
            self.show_itinerary_window()

        except ValueError:
            self.error_label.configure(text="Error: Please enter valid numeric values!")

    def show_itinerary_window(self):
        self.main_menu_frame.pack_forget()
        self.itinerary_frame.pack(fill="both", expand=True, padx=30, pady=30)

        for widget in self.itinerary_frame.winfo_children():
            widget.destroy()

        ctk.CTkLabel(self.itinerary_frame, text="Your Itinerary", font=TITLE_FONT, text_color=TEXT_COLOR).pack(pady=(20, 5))
        
        weather_text = f"Forecast: {self.gen.weather_status} | Temp: {self.gen.temperature}°C"
        ctk.CTkLabel(self.itinerary_frame, text=weather_text, font=("Helvetica", 14), text_color="#7A8093").pack(pady=0)

        self.text_area = ctk.CTkTextbox(
            self.itinerary_frame, 
            width=400, height=380, 
            font=("Consolas", 13), 
            fg_color="#F4F5F8",
            text_color=TEXT_COLOR,
            corner_radius=10
        )
        self.text_area.pack(pady=20)

        schedule = self.gen.build_daily_schedule()
        
        display_text = f"DESTINATION: {self.gen.city.upper()}\n"
        display_text += f"STYLE: {self.gen.style} | BUDGET: {self.gen.budget}€\n"
        display_text += "="*45 + "\n"
        
        for day, acts in schedule.items():
            display_text += f"\n[ {day.upper()} ]\n"
            for slot, act in acts:
                display_text += f" • {slot}: {act.name} ({act.cost}€)\n"
        
        display_text += f"\n"+"="*45 + "\n"
        display_text += f"TOTAL ESTIMATED COST: {self.gen.calculate_total_cost()}€"
        
        self.current_itinerary = display_text
        self.text_area.insert("0.0", display_text)

        btn_frame = ctk.CTkFrame(self.itinerary_frame, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        ctk.CTkButton(
            btn_frame, text="Back", font=BUTTON_FONT, 
            fg_color="#E4E6EB", text_color=TEXT_COLOR, hover_color="#D8DADF", 
            corner_radius=20, width=120, height=40,
            command=self.show_main_menu
        ).pack(side="left", padx=10)
        
        ctk.CTkButton(
            btn_frame, text="Save Plan", font=BUTTON_FONT, 
            fg_color=ACCENT_COLOR, hover_color=HOVER_COLOR, 
            corner_radius=20, width=120, height=40,
            command=self.save_itinerary
        ).pack(side="left", padx=10)

    def save_itinerary(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            fm = FileManager(file_path)
            if fm.save_as_txt(self.current_itinerary):
                messagebox.showinfo("Success", "Itinerary saved successfully!")

if __name__ == "__main__":
    app = App()
    app.mainloop()