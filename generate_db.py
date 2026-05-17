import json
import random

cities = ["Riga", "Berlin", "Istanbul", "Vienna", "Warsaw"]
categories = ["Culture", "Nature", "Nightlife", "Shopping"]

bases = {
    "Culture": ["National Museum", "History Museum", "Art Gallery", "Old Town Tour", "Castle Visit", "Cathedral", "Archaeology Museum", "Modern Art Center", "War Memorial", "Historic Ruins", "Heritage Site", "Science Museum", "Folk Museum", "Architecture Tour", "Opera House", "City Monument", "Royal Palace", "Historic Library", "Classic Theater", "Cultural Center", "Underground Tour"],
    "Nature": ["City Park", "River Cruise", "Botanical Garden", "Forest Hike", "Lake Picnic", "Hill Viewpoint", "Nature Reserve", "Coastal Walk", "Zoo Visit", "Aquarium", "Island Tour", "Mountain Bike Trail", "Waterfall Visit", "Sunset Point", "Bird Watching", "Eco Trail", "National Park", "Green Valley", "Cave Exploration", "Wildlife Park", "Spring Gardens"],
    "Nightlife": ["Skyline Bar", "Pub Crawl", "Underground Club", "Jazz Lounge", "Street Food Market", "Rooftop Party", "Craft Brewery", "Cocktail Lounge", "Night Market", "Comedy Club", "Dance Hall", "Beach Club", "Night Cruise", "Speakeasy Bar", "Techno Club", "Wine Tasting", "Karaoke Night", "Casino", "Night Walking Tour", "Concert Arena", "Late Night Diner"],
    "Shopping": ["Grand Mall", "Vintage Flea Market", "Boutique Street", "Designer Outlet", "Local Craft Market", "Antique Shop", "Souvenir District", "Farmers Market", "Luxury Avenue", "Electronics Hub", "Book Market", "Artisan Quarter", "Fashion Square", "Jewelry Bazaar", "Spice Market", "Thrift Store", "Pop-up Market", "Shoe District", "Department Store", "Pedestrian Street", "Sunday Market"]
}

activities = []
item_id = 1

for city in cities:
    for category in categories:
        num_activities = len(bases[category])
        for i in range(num_activities):
            name = f"{city} {bases[category][i]}"
            
            if category == "Nature":
                cost = random.choice([0.0, 0.0, 5.0, 10.0]) 
                is_indoor = False
            elif category == "Shopping":
                cost = 0.0 
                is_indoor = True
            elif category == "Nightlife":
                cost = round(random.uniform(15.0, 50.0))
                is_indoor = True
            else: 
                cost = random.choice([0.0, 0.0, 5.0, 10.0, 15.0, 20.0, 25.0])
                is_indoor = random.choice([True, True, False])
            
            duration = random.randint(1, 4)

            activities.append({
                "id": item_id,
                "city": city,
                "name": name,
                "category": category,
                "cost": float(cost),
                "duration": duration,
                "is_indoor": is_indoor
            })
            item_id += 1

with open("activities.json", "w", encoding="utf-8") as f:
    json.dump(activities, f, indent=2, ensure_ascii=False)

print(f"Basarili! {len(activities)} adet aktivite activities.json dosyasina kaydedildi.")