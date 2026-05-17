import json
import random
import requests

class Activity:
    def __init__(self, name, cost, category, is_indoor):
        self.name = name
        self.cost = cost
        self.category = category
        self.is_indoor = is_indoor

    def __repr__(self):
        return f"{self.name} ({self.cost}€)"

class ItineraryGenerator:
    def __init__(self, budget, duration, city, style):
        self.budget = float(budget)
        self.duration = int(duration)
        self.city = city
        self.style = style
        self.activities_db = []
        self.selected_activities = []
        self.weather_status = "Sunny"
        self.temperature = "N/A"
        self.load_data()

    def load_data(self):
        try:
            with open('data/activities.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.activities_db = [Activity(a['name'], a['cost'], a['category'], a['is_indoor']) 
                                    for a in data if a['city'].lower() == self.city.lower()]
        except Exception as e:
            print(f"Error loading data: {e}")

    def fetch_weather(self):
        api_key = "d2e41826c2e8f55a5354c6e618da2d60" 
        url = f"http://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={api_key}&units=metric"
        
        try:
            response = requests.get(url)
            data = response.json()
            
            if response.status_code == 200:
                weather_main = data['weather'][0]['main']
                self.temperature = round(data['main']['temp'])
                
                if weather_main in ['Rain', 'Snow', 'Thunderstorm', 'Drizzle']:
                    self.weather_status = "Rainy"
                else:
                    self.weather_status = "Sunny"
            else:
                self.weather_status = "Sunny"
        except Exception as e:
            print(f"Weather API Error: {e}")
            self.weather_status = "Sunny"

    def filter_activities(self):
        filtered = [a for a in self.activities_db if a.category == self.style]
        if self.weather_status == "Rainy":
            filtered = [a for a in filtered if a.is_indoor]
        
        random.shuffle(filtered)
        
        self.selected_activities = []
        current_total = 0
        needed = self.duration * 3
        
        free_acts = [a for a in filtered if a.cost == 0]
        paid_acts = [a for a in filtered if a.cost > 0]
        
        for _ in range(needed):
            remaining_budget = self.budget - current_total
            
            affordable_paid = [a for a in paid_acts if a.cost <= remaining_budget]
            
            chosen = None
            
            if affordable_paid and remaining_budget > (self.budget * 0.3):
                pool = affordable_paid + free_acts
                if pool:
                    chosen = random.choice(pool)
            else:
                if free_acts:
                    chosen = random.choice(free_acts)
                elif affordable_paid:
                    chosen = random.choice(affordable_paid)
            
            if not chosen:
                break
                
            self.selected_activities.append(chosen)
            current_total += chosen.cost
            
            if chosen in free_acts:
                free_acts.remove(chosen)
            if chosen in paid_acts:
                paid_acts.remove(chosen)
                
        return self.selected_activities

    def calculate_total_cost(self):
        return sum(a.cost for a in self.selected_activities)

    def build_daily_schedule(self):
        schedule = {}
        for day in range(1, self.duration + 1):
            day_acts = self.selected_activities[(day-1)*3 : day*3]
            slots = ["Morning", "Afternoon", "Evening"]
            schedule[f"Day {day}"] = list(zip(slots, day_acts))
        return schedule