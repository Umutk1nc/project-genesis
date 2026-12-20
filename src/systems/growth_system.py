import helpers
import config

class GrowthManager:
    def __init__(self):
        self.general=helpers.General()
        self.save_manager=helpers.SaveManager()
        self.foods_file=self.save_manager.read_file(config.FOODS_PATH)

    def update_crops(self):
        ...


    def is_crop_day_passed(self):
        ...


    def grow_crop(self):
        ...


    def calculate_newly_ready(self):
        ...