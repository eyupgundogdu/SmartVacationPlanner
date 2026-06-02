import json
import random
import requests
from abc import ABC, abstractmethod

class Activity(ABC):
    def __init__(self, name, cost, category, is_indoor, activity_type=""):
        self._name = name
        self._cost = cost
        self._category = category
        self._is_indoor = is_indoor
        self._activity_type = activity_type

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

    @property
    def cost(self):
        return self._cost
    
    @cost.setter
    def cost(self, value):
        if value < 0:
            raise ValueError("Cost cannot be negative")
        self._cost = value

    @property
    def category(self):
        return self._category

    @property
    def is_indoor(self):
        return self._is_indoor

    @property
    def activity_type(self):
        return self._activity_type

    def get_info(self, detailed=False):
        """Demonstrates method overloading via default parameters"""
        if detailed:
            return f"{self._name} [{self._category}] - {self._cost}€ (Indoor: {self._is_indoor})"
        return f"{self._name} ({self._cost}€)"

    @abstractmethod
    def get_activity_summary(self):
        pass

    def __repr__(self):
        return self.get_info()


class WorkoutActivity(Activity):
    def __init__(self, name, cost, category, is_indoor, calories_burned, activity_type):
        super().__init__(name, cost, category, is_indoor, activity_type)
        self._calories_burned = calories_burned
        self.is_workout = True
        self.is_macro_friendly = False

    @property
    def calories_burned(self):
        return self._calories_burned

    def get_activity_summary(self):
        return f"Workout: {self.name} burns {self.calories_burned} kcal."


class DiningActivity(Activity):
    def __init__(self, name, cost, category, is_indoor, activity_type):
        super().__init__(name, cost, category, is_indoor, activity_type)
        self.is_workout = False
        self.is_macro_friendly = True
        self.calories_burned = 0

    def get_activity_summary(self):
        return f"Dining: {self.name} is a macro-friendly spot."


class TourActivity(Activity):
    def __init__(self, name, cost, category, is_indoor, calories_burned):
        super().__init__(name, cost, category, is_indoor, activity_type="General")
        self.is_workout = False
        self.is_macro_friendly = False
        self._calories_burned = calories_burned

    @property
    def calories_burned(self):
        return self._calories_burned

    def get_activity_summary(self):
        return f"Tour: {self.name} in category {self.category}."


class ItineraryGenerator:
    ACTIVITIES_PER_DAY = 3

    def __init__(self, budget, duration, city, style, db_path, api_key, fitness_mode=False):
        self.budget = float(budget)
        self.duration = int(duration)
        self.city = city
        self.style = style
        self.fitness_mode = fitness_mode
        
        if self.fitness_mode:
            self.db_path = "data/fitness_activities.json"
        else:
            self.db_path = "data/activities.json"
            
        self.api_key = api_key
        self.activities_db = []
        self.selected_activities = []
        self.weather_status = "Sunny"
        self.temperature = "N/A"
        self.load_data()

    def load_data(self):
        try:
            with open(self.db_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                for a in data:
                    if a['city'].lower() != self.city.lower():
                        continue
                        
                    is_workout = a.get('is_workout', False)
                    is_macro = a.get('is_macro_friendly', False)
                    
                    if is_workout:
                        obj = WorkoutActivity(
                            name=a['name'], cost=a['cost'], category=a['category'], 
                            is_indoor=a['is_indoor'], calories_burned=a.get('calories_burned', 0), 
                            activity_type=a.get('activity_type', 'Workout')
                        )
                    elif is_macro:
                        obj = DiningActivity(
                            name=a['name'], cost=a['cost'], category=a['category'], 
                            is_indoor=a['is_indoor'], activity_type=a.get('activity_type', 'Healthy Dining')
                        )
                    else:
                        obj = TourActivity(
                            name=a['name'], cost=a['cost'], category=a['category'], 
                            is_indoor=a['is_indoor'], calories_burned=a.get('calories_burned', 0)
                        )
                        
                    self.activities_db.append(obj)
        except Exception as e:
            print(f"Error loading data: {e}")

    def fetch_weather(self):
        url = f"https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={self.api_key}&units=metric"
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
        self.selected_activities = []
        needed_days = self.duration
        
        if self.fitness_mode:
            workouts = [a for a in self.activities_db if a.is_workout]
            macro_friendly = [a for a in self.activities_db if a.is_macro_friendly]
            
            if self.weather_status == "Rainy":
                workouts = [a for a in workouts if a.is_indoor]
                macro_friendly = [a for a in macro_friendly if a.is_indoor]
                
            current_total = 0
            
            for _ in range(needed_days):
                daily_selection = []
                
                for _ in range(2):
                    remaining_budget = self.budget - current_total
                    affordable_workouts = [a for a in workouts if a.cost <= remaining_budget and a not in daily_selection]
                    if affordable_workouts:
                        chosen = random.choice(affordable_workouts)
                        daily_selection.append(chosen)
                        current_total += chosen.cost
                
                remaining_budget = self.budget - current_total
                affordable_macros = [a for a in macro_friendly if a.cost <= remaining_budget and a not in daily_selection]
                if affordable_macros:
                    chosen = random.choice(affordable_macros)
                    daily_selection.append(chosen)
                    current_total += chosen.cost
                    
                self.selected_activities.extend(daily_selection)
                
            return self.selected_activities

        filtered = [a for a in self.activities_db if a.category == self.style]
        if self.weather_status == "Rainy":
            filtered = [a for a in filtered if a.is_indoor]
        
        current_total = 0
        needed = self.duration * self.ACTIVITIES_PER_DAY
        
        free_acts = [a for a in filtered if a.cost == 0]
        paid_acts = [a for a in filtered if a.cost > 0]
        
        for _ in range(needed):
            remaining_budget = self.budget - current_total
            
            last_act = self.selected_activities[-1] if self.selected_activities else None
            
            affordable_paid = [a for a in paid_acts if a.cost <= remaining_budget and a != last_act]
            available_free = [a for a in free_acts if a != last_act]
            
            chosen = None
            if affordable_paid and remaining_budget > (self.budget * 0.3):
                pool = affordable_paid + available_free
                if pool:
                    chosen = random.choice(pool)
            else:
                if available_free:
                    chosen = random.choice(available_free)
                elif affordable_paid:
                    chosen = random.choice(affordable_paid)
            
            if not chosen:
                break
                
            self.selected_activities.append(chosen)
            current_total += chosen.cost
                
        return self.selected_activities

    def calculate_total_cost(self):
        return sum(a.cost for a in self.selected_activities)

    def calculate_total_calories(self):
        return sum(a.calories_burned for a in self.selected_activities)

    def build_daily_schedule(self):
        schedule = {}
        for day in range(1, self.duration + 1):
            start_idx = (day - 1) * self.ACTIVITIES_PER_DAY
            end_idx = day * self.ACTIVITIES_PER_DAY
            day_acts = self.selected_activities[start_idx : end_idx]
            slots = ["Morning", "Afternoon", "Evening"]
            schedule[f"Day {day}"] = list(zip(slots, day_acts))
        return schedule