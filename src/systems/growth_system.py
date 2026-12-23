import helpers
import config

class GrowthManager:
    def __init__(self):
        self.general=helpers.General()
        self.save_manager=helpers.SaveManager()
        self.foods_file=self.save_manager.read_file(config.FOODS_PATH)

    def update_crops(self,save_file):
        current_time = self.general.get_total_hours(save_file["time_system"]["day"], save_file["time_system"]["hour"])
        for field_index,field in enumerate(save_file["fields"]):
            for crop in field["crops"]:
                if self.is_crop_day_passed(crop,current_time):
                    self.grow_crop(crop,field_index)



    def is_crop_day_passed(self, crop, current_time):
        planted_data = crop.get("planted_time", {"day": 0, "hour": 0})
        planted_hours = self.general.get_total_hours(planted_data["day"], planted_data["hour"])
        elapsed_hours = current_time - planted_hours
        return elapsed_hours > 0 and elapsed_hours % config.DAY_PERIOD == 0


    def grow_crop(self,crop,field_index):
        crop["elapsed_days"]+=1
        newly_ready=self.calculate_newly_ready(crop)
        if newly_ready>0:
            crop["ready"]+=newly_ready
            name=self.general.food_finder(crop["food"],"name",self.foods_file)
            print(f"🌱 Field {field_index}: {newly_ready} {name} became ready to harvest!")


    def calculate_newly_ready(self,crop):
        deviation=self.foods_file[crop["food"]]["deviation"]
        min_growth_time=crop["growth_time"]-deviation
        max_growth_time=crop["growth_time"]+deviation
        unripe=crop["amount"]-crop["ready"]
        if unripe<=0 or crop["elapsed_days"]<min_growth_time:
            return 0
        else:  
            progress= (crop["elapsed_days"]-min_growth_time)/(max_growth_time-min_growth_time)# deviation*2
            progress=self.general.limit_value(progress,0,1)
            probability=self.general.growth_curve(progress)
            return self.general.calculate_amount(unripe,probability)
