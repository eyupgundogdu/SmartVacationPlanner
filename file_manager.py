class FileManager:
    def __init__(self, file_path="itinerary.txt"):
        self.file_path = file_path

    def save_as_txt(self, itinerary_data):
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                f.write(itinerary_data)
            return True
        except Exception as e:
            print(f"Error saving file: {e}")
            return False
