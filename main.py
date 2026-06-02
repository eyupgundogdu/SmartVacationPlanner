import customtkinter as ctk
from logic import ItineraryGenerator
from file_manager import FileManager
from tkinter import messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageDraw

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

API_KEY = "d2e41826c2e8f55a5354c6e618da2d60"
DB_PATH = "data/activities.json"

BG_NORMAL = "#E2E8F0"        
CARD_NORMAL = "#F8FAFC"      
BORDER_NORMAL = "#CBD5E1"    
TEXT_NORMAL = "#0F172A"      
ACCENT_NORMAL = "#0EA5E9"    
HOVER_NORMAL = "#0284C7"     

BG_FITNESS = "#020617"        
CARD_FITNESS = "#0F172A"      
BORDER_FITNESS = "#1E293B"    
TEXT_FITNESS = "#F8FAFC"      
ACCENT_FITNESS = "#10B981"    
HOVER_FITNESS = "#059669"     

TITLE_FONT = ("Helvetica", 24, "bold")
LABEL_FONT = ("Helvetica", 13, "bold")
INPUT_FONT = ("Helvetica", 13)
BUTTON_FONT = ("Helvetica", 14, "bold")

def create_circle_icon(color):
    img = Image.new("RGBA", (20, 20), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse((0, 0, 19, 19), fill=color)
    return ctk.CTkImage(light_image=img, dark_image=img, size=(16, 16))

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Smart Vacation Planner - v2.0")
        self.geometry("750x850")
        
        self.bg_color = BG_NORMAL
        self.card_color = CARD_NORMAL
        self.border_color = BORDER_NORMAL
        self.text_color = TEXT_NORMAL
        self.accent_color = ACCENT_NORMAL
        self.hover_color = HOVER_NORMAL
        
        self.configure(fg_color=self.bg_color)
        self.current_itinerary = ""
        self.fitness_switch_var = ctk.BooleanVar(value=False)

        self.sidebar_frame = ctk.CTkFrame(self, fg_color=self.bg_color, border_width=0, width=180, corner_radius=0)
        self.sidebar_frame.pack(side="left", fill="y")

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="MENU", font=("Helvetica", 18, "bold"), text_color=self.accent_color)
        self.logo_label.pack(pady=(40, 30))

        self.btn_welcome = ctk.CTkButton(self.sidebar_frame, text=" Welcome", image=create_circle_icon("#3B82F6"), anchor="w", font=BUTTON_FONT, corner_radius=10, height=40, command=self.show_welcome)
        self.btn_welcome.pack(pady=5, padx=15, fill="x")

        self.btn_planner = ctk.CTkButton(self.sidebar_frame, text=" Trip Planner", image=create_circle_icon("#10B981"), anchor="w", font=BUTTON_FONT, corner_radius=10, height=40, command=self.show_planner)
        self.btn_planner.pack(pady=5, padx=15, fill="x")

        self.btn_settings = ctk.CTkButton(self.sidebar_frame, text=" Settings", image=create_circle_icon("#F59E0B"), anchor="w", font=BUTTON_FONT, corner_radius=10, height=40, command=self.show_settings)
        self.btn_settings.pack(pady=5, padx=15, fill="x")

        self.btn_about = ctk.CTkButton(self.sidebar_frame, text=" About", image=create_circle_icon("#8B5CF6"), anchor="w", font=BUTTON_FONT, corner_radius=10, height=40, command=self.show_about)
        self.btn_about.pack(pady=5, padx=15, fill="x")

        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.pack(side="right", fill="both", expand=True)

        self.welcome_frame = ctk.CTkFrame(self.content_frame, fg_color=self.card_color, border_width=1, border_color=self.border_color, corner_radius=20)
        self.settings_frame = ctk.CTkFrame(self.content_frame, fg_color=self.card_color, border_width=1, border_color=self.border_color, corner_radius=20)
        self.planner_frame = ctk.CTkFrame(self.content_frame, fg_color=self.card_color, border_width=1, border_color=self.border_color, corner_radius=20)
        self.itinerary_frame = ctk.CTkFrame(self.content_frame, fg_color=self.card_color, border_width=1, border_color=self.border_color, corner_radius=20)
        self.about_frame = ctk.CTkFrame(self.content_frame, fg_color=self.card_color, border_width=1, border_color=self.border_color, corner_radius=20)

        self.build_welcome_page()
        self.build_settings_page()
        self.build_planner_page()
        self.build_about_page()

        self.show_welcome()

    def update_button_states(self, active_btn):
        buttons = [self.btn_welcome, self.btn_planner, self.btn_settings, self.btn_about]
        for btn in buttons:
            if btn == active_btn:
                btn.configure(fg_color=self.accent_color, text_color="#FFFFFF", hover_color=self.hover_color)
            else:
                btn.configure(fg_color="transparent", text_color=self.text_color, hover_color=self.border_color)

    def hide_all_frames(self):
        for frame in [self.welcome_frame, self.settings_frame, self.planner_frame, self.itinerary_frame, self.about_frame]:
            frame.pack_forget()

    def show_welcome(self):
        self.hide_all_frames()
        self.update_button_states(self.btn_welcome)
        self.welcome_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def show_settings(self):
        self.hide_all_frames()
        self.update_button_states(self.btn_settings)
        self.settings_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def show_planner(self):
        self.hide_all_frames()
        self.update_button_states(self.btn_planner)
        self.planner_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def show_itinerary(self):
        self.hide_all_frames()
        self.update_button_states(self.btn_planner)
        self.itinerary_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def show_about(self):
        self.hide_all_frames()
        self.update_button_states(self.btn_about)
        self.about_frame.pack(fill="both", expand=True, padx=20, pady=20)

    def update_ui_theme(self):
        self.configure(fg_color=self.bg_color)
        self.sidebar_frame.configure(fg_color=self.bg_color)
        self.logo_label.configure(text_color=self.accent_color)
        
        for frame in [self.welcome_frame, self.settings_frame, self.planner_frame, self.itinerary_frame, self.about_frame]:
            frame.configure(fg_color=self.card_color, border_color=self.border_color)
        
        self.build_welcome_page()
        self.build_settings_page()
        self.build_planner_page()
        self.build_about_page()

        if self.welcome_frame.winfo_ismapped(): self.show_welcome()
        elif self.settings_frame.winfo_ismapped(): self.show_settings()
        elif self.about_frame.winfo_ismapped(): self.show_about()
        elif self.itinerary_frame.winfo_ismapped(): self.show_itinerary()
        else: self.show_planner()

    def toggle_fitness_mode(self):
        if self.fitness_switch_var.get():
            self.bg_color, self.card_color, self.border_color = BG_FITNESS, CARD_FITNESS, BORDER_FITNESS
            self.text_color, self.accent_color, self.hover_color = TEXT_FITNESS, ACCENT_FITNESS, HOVER_FITNESS
        else:
            self.bg_color, self.card_color, self.border_color = BG_NORMAL, CARD_NORMAL, BORDER_NORMAL
            self.text_color, self.accent_color, self.hover_color = TEXT_NORMAL, ACCENT_NORMAL, HOVER_NORMAL
        self.update_ui_theme()

    def build_welcome_page(self):
        for w in self.welcome_frame.winfo_children(): w.destroy()
        
        ctk.CTkLabel(self.welcome_frame, text="WELCOME TO", font=("Helvetica", 18, "bold"), text_color="#64748B").pack(pady=(180, 5))
        ctk.CTkLabel(self.welcome_frame, text="SMART PLANNER", font=("Helvetica", 42, "bold"), text_color=self.accent_color).pack(pady=(0, 15))
        
        line = ctk.CTkFrame(self.welcome_frame, width=120, height=4, fg_color=self.accent_color, corner_radius=2)
        line.pack(pady=10)

        ctk.CTkLabel(self.welcome_frame, text="Your ultimate vacation and fitness camp planner.", font=("Helvetica", 15), text_color=self.text_color).pack(pady=(15, 45))
        
        ctk.CTkButton(self.welcome_frame, text="START PLANNING", font=("Helvetica", 16, "bold"), fg_color=self.accent_color, hover_color=self.hover_color, corner_radius=25, width=220, height=50, command=self.show_planner).pack(pady=10)

    def build_settings_page(self):
        for w in self.settings_frame.winfo_children(): w.destroy()
        ctk.CTkLabel(self.settings_frame, text="Settings", font=TITLE_FONT, text_color=self.text_color).pack(pady=(40, 30))
        
        input_bg = "#F1F5F9" if self.bg_color == BG_NORMAL else "#1E293B"
        input_border = "#E2E8F0" if self.bg_color == BG_NORMAL else "#334155"

        ctk.CTkLabel(self.settings_frame, text="API Key (Weather)", font=LABEL_FONT, text_color=self.text_color).pack(anchor="w", padx=60)
        ctk.CTkEntry(self.settings_frame, width=380, height=45, font=INPUT_FONT, border_color=input_border, fg_color=input_bg, text_color=self.text_color).pack(pady=(5, 20))

        ctk.CTkLabel(self.settings_frame, text="Default Currency", font=LABEL_FONT, text_color=self.text_color).pack(anchor="w", padx=60)
        ctk.CTkOptionMenu(self.settings_frame, values=["EUR (€)", "USD ($)"], width=380, height=45, font=INPUT_FONT, fg_color=input_bg, text_color=self.text_color, button_color=input_border).pack(pady=(5, 30))

        ctk.CTkButton(self.settings_frame, text="Save Settings", font=BUTTON_FONT, fg_color=self.accent_color, hover_color=self.hover_color, corner_radius=20, width=220, height=45).pack(pady=20)

    def build_about_page(self):
        for w in self.about_frame.winfo_children(): w.destroy()
        ctk.CTkLabel(self.about_frame, text="About the Project", font=TITLE_FONT, text_color=self.text_color).pack(pady=(40, 30))
        
        ctk.CTkLabel(self.about_frame, text="Course: Individual project 2", font=LABEL_FONT, text_color=self.text_color).pack(pady=10)
        ctk.CTkLabel(self.about_frame, text="Developer: Ahmet Eyup Gundogdu", font=LABEL_FONT, text_color=self.text_color).pack(pady=10)
        ctk.CTkLabel(self.about_frame, text="Student ID: 86828", font=LABEL_FONT, text_color=self.text_color).pack(pady=10)
        ctk.CTkLabel(self.about_frame, text="University: Transporta un sakaru institūts (TSI)", font=LABEL_FONT, text_color=self.text_color).pack(pady=10)

    def build_planner_page(self):
        for w in self.planner_frame.winfo_children(): w.destroy()
        ctk.CTkLabel(self.planner_frame, text="Plan Your Trip", font=TITLE_FONT, text_color=self.text_color).pack(pady=(30, 20))
        
        input_bg = "#F1F5F9" if self.bg_color == BG_NORMAL else "#1E293B"
        input_border = "#E2E8F0" if self.bg_color == BG_NORMAL else "#334155"

        ctk.CTkLabel(self.planner_frame, text="Destination City", font=LABEL_FONT, text_color=self.text_color).pack(anchor="w", padx=60)
        self.city_dropdown = ctk.CTkOptionMenu(self.planner_frame, values=["Riga", "Berlin", "Istanbul", "Vienna", "Warsaw"], width=380, height=45, font=INPUT_FONT, fg_color=input_bg, text_color=self.text_color, button_color=input_border)
        self.city_dropdown.pack(pady=(5, 15))

        ctk.CTkLabel(self.planner_frame, text="Total Budget (€)", font=LABEL_FONT, text_color=self.text_color).pack(anchor="w", padx=60)
        self.budget_entry = ctk.CTkEntry(self.planner_frame, width=380, height=45, font=INPUT_FONT, border_color=input_border, fg_color=input_bg, text_color=self.text_color)
        self.budget_entry.pack(pady=(5, 15))

        ctk.CTkLabel(self.planner_frame, text="Trip Duration (Days)", font=LABEL_FONT, text_color=self.text_color).pack(anchor="w", padx=60)
        self.duration_entry = ctk.CTkEntry(self.planner_frame, width=380, height=45, font=INPUT_FONT, border_color=input_border, fg_color=input_bg, text_color=self.text_color)
        self.duration_entry.pack(pady=(5, 15))

        ctk.CTkLabel(self.planner_frame, text="Travel Style", font=LABEL_FONT, text_color=self.text_color).pack(anchor="w", padx=60)
        self.style_dropdown = ctk.CTkOptionMenu(self.planner_frame, values=["Culture", "Nature", "Nightlife", "Shopping"], width=380, height=45, font=INPUT_FONT, fg_color=input_bg, text_color=self.text_color, button_color=input_border)
        self.style_dropdown.pack(pady=(5, 15))
        
        if self.bg_color == BG_FITNESS:
            self.style_dropdown.configure(state="disabled")

        self.fitness_switch = ctk.CTkSwitch(self.planner_frame, text="Strict Fitness & Nutrition Mode", variable=self.fitness_switch_var, font=LABEL_FONT, text_color=self.text_color, button_color=self.accent_color, button_hover_color=self.hover_color, command=self.toggle_fitness_mode)
        self.fitness_switch.pack(anchor="w", padx=60, pady=(15, 20))

        self.error_label = ctk.CTkLabel(self.planner_frame, text="", text_color=self.accent_color, font=LABEL_FONT)
        self.error_label.pack(pady=5)

        ctk.CTkButton(self.planner_frame, text="Generate Plan", font=BUTTON_FONT, fg_color=self.accent_color, hover_color=self.hover_color, corner_radius=20, width=220, height=45, command=self.handle_generate_button).pack(pady=5)

    def handle_generate_button(self):
        city = self.city_dropdown.get()
        budget_raw = self.budget_entry.get()
        duration_raw = self.duration_entry.get()
        style = self.style_dropdown.get()
        is_fitness_mode = self.fitness_switch_var.get()

        if not budget_raw or not duration_raw:
            self.error_label.configure(text="Error: All fields are required!")
            return

        try:
            budget = float(budget_raw)
            duration = int(duration_raw)
            
            self.gen = ItineraryGenerator(budget, duration, city, style, db_path=DB_PATH, api_key=API_KEY, fitness_mode=is_fitness_mode)
            self.gen.fetch_weather()
            activities = self.gen.filter_activities()
            
            if not activities:
                self.error_label.configure(text="Error: Budget too low!")
                return
            
            self.error_label.configure(text="")
            self.build_itinerary_page()
            self.show_itinerary()

        except ValueError:
            self.error_label.configure(text="Error: Please enter valid numeric values!")

    def build_itinerary_page(self):
        for widget in self.itinerary_frame.winfo_children(): widget.destroy()

        ctk.CTkLabel(self.itinerary_frame, text="Your Itinerary", font=TITLE_FONT, text_color=self.text_color).pack(pady=(25, 5))
        ctk.CTkLabel(self.itinerary_frame, text=f"Forecast: {self.gen.weather_status} | Temp: {self.gen.temperature}°C", font=("Helvetica", 14), text_color="#64748B").pack(pady=0)

        self.scroll_frame = ctk.CTkScrollableFrame(self.itinerary_frame, height=280, fg_color="transparent")
        self.scroll_frame.pack(pady=15, fill="both", expand=True)

        schedule = self.gen.build_daily_schedule()
        save_text = f"DESTINATION: {self.gen.city.upper()}\nMODE: {'STRICT FITNESS' if self.gen.fitness_mode else 'NORMAL TRAVEL'}\n" + "="*45 + "\n"

        daily_data = []
        days_labels = []

        for day, acts in schedule.items():
            card_bg = "#1E293B" if self.bg_color == BG_FITNESS else "#F1F5F9"
            day_card = ctk.CTkFrame(self.scroll_frame, fg_color=card_bg, border_width=1, border_color=self.border_color, corner_radius=10)
            day_card.pack(pady=5, padx=15, fill="x")
            
            ctk.CTkLabel(day_card, text=f"{day.upper()}", font=("Helvetica", 16, "bold"), text_color=self.accent_color).pack(anchor="w", padx=15, pady=(8, 2))
            save_text += f"\n[ {day.upper()} ]\n"
            
            day_metric = 0
            
            for slot, act in acts:
                row_frame = ctk.CTkFrame(day_card, fg_color="transparent")
                row_frame.pack(fill="x", padx=15, pady=4)
                
                if self.gen.fitness_mode:
                    icon_color = "#EF4444" if getattr(act, 'is_workout', False) else "#10B981"
                    act_name_label = f"{slot}: {act.name} ({act.activity_type})"
                    act_detail_label = f"{act.cost}€ | {act.calories_burned} kcal"
                    day_metric += act.calories_burned
                    save_text += f" * {slot}: {act.name} ({act.cost}€) | Type: {act.activity_type} | Burn: {act.calories_burned} kcal\n"
                else:
                    icon_color = "#0EA5E9"
                    act_name_label = f"{slot}: {act.name}"
                    act_detail_label = f"{act.cost}€"
                    day_metric += act.cost
                    save_text += f" * {slot}: {act.name} ({act.cost}€)\n"
                
                icon_dot = ctk.CTkFrame(row_frame, width=10, height=10, corner_radius=5, fg_color=icon_color)
                icon_dot.pack(side="left", padx=(0, 8))
                
                ctk.CTkLabel(row_frame, text=act_name_label, font=("Helvetica", 13, "bold"), text_color=self.text_color).pack(side="left")
                ctk.CTkLabel(row_frame, text=act_detail_label, font=("Helvetica", 12, "bold"), text_color=self.accent_color).pack(side="right")
                
            daily_data.append(day_metric)
            days_labels.append(day)

        self.draw_graph(daily_data, days_labels)

        summary_bg = "#1E293B" if self.bg_color == BG_FITNESS else "#F1F5F9"
        summary_frame = ctk.CTkFrame(self.itinerary_frame, fg_color=summary_bg, border_width=1, border_color=self.border_color, corner_radius=10)
        summary_frame.pack(fill="x", padx=25, pady=(10, 15))
        
        ctk.CTkLabel(summary_frame, text=f"Total Cost: {self.gen.calculate_total_cost()}€", font=("Helvetica", 15, "bold"), text_color=self.text_color).pack(side="left", padx=20, pady=12)
        
        if self.gen.fitness_mode:
            ctk.CTkLabel(summary_frame, text=f"Total Burn: {self.gen.calculate_total_calories()} kcal", font=("Helvetica", 15, "bold"), text_color=self.accent_color).pack(side="right", padx=20, pady=12)
            save_text += f"TOTAL ESTIMATED CALORIES BURNED: {self.gen.calculate_total_calories()} kcal\n"

        save_text += f"\n"+"="*45 + f"\nTOTAL ESTIMATED COST: {self.gen.calculate_total_cost()}€\n"
        self.current_itinerary = save_text

        btn_frame = ctk.CTkFrame(self.itinerary_frame, fg_color="transparent")
        btn_frame.pack(pady=10)
        
        btn_bg = "#334155" if self.bg_color == BG_FITNESS else "#CBD5E1"
        btn_hover = "#475569" if self.bg_color == BG_FITNESS else "#94A3B8"
        
        ctk.CTkButton(
            btn_frame, text="Back", font=BUTTON_FONT, fg_color=btn_bg, text_color=self.text_color, 
            hover_color=btn_hover, corner_radius=20, width=130, height=45, command=self.show_planner
        ).pack(side="left", padx=15)
        
        ctk.CTkButton(
            btn_frame, text="Save Plan", font=BUTTON_FONT, fg_color=self.accent_color, 
            hover_color=self.hover_color, text_color="#FFFFFF", corner_radius=20, width=130, height=45, command=self.save_itinerary
        ).pack(side="left", padx=15)

    def draw_graph(self, data, labels):
        fig, ax = plt.subplots(figsize=(5, 2.2), dpi=100)
        fig.patch.set_facecolor(self.card_color)
        ax.set_facecolor(self.card_color)
        
        bars = ax.bar(labels, data, color=self.accent_color, width=0.4)
        ax.tick_params(colors=self.text_color)
        for spine in ax.spines.values(): spine.set_color(self.border_color)
            
        title = "Daily Calories Burned" if self.fitness_switch_var.get() else "Daily Cost (€)"
        ax.set_title(title, color=self.text_color, fontsize=11, pad=10)
        
        fig.tight_layout()
        
        graph_frame = ctk.CTkFrame(self.itinerary_frame, fg_color="transparent")
        graph_frame.pack(pady=5, padx=25, fill="x")
        
        canvas = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def save_itinerary(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            fm = FileManager(file_path)
            if fm.save_as_txt(self.current_itinerary):
                messagebox.showinfo("Success", "Itinerary saved successfully!")

if __name__ == "__main__":
    app = App()
    app.mainloop()