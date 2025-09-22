import datetime
import config

class CropTwin:
    def __init__(self):
        self.name = config.CROP_NAME
        self.stage = config.INITIAL_STAGE
        self.height = config.INITIAL_HEIGHT
        self.health = config.INITIAL_HEALTH
        self.last_update = str(datetime.date.today())

    def update(self, weather):
        growth = weather["temperature"]/30
        moisture = weather["humidity"]/60 if weather["humidity"]<60 else 1
        self.height += growth * moisture
        if weather["rainfall"] < 2:
            self.health -= 2
        else:
            self.health = min(100, self.health+1)
        self.stage = "Tillering" if self.height > 15 else "Seedling"
        self.last_update = str(datetime.date.today())

    def process_action(self, action):
        if action == "irrigate":
            self.health += 3
        if action == "fertilize":
            self.height += 0.5
        self.health = min(100, self.health)

twin = CropTwin()
