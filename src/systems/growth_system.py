import math

import helpers
import config

class GrowthManager:
    def __init__(self):
        self.general=helpers.General()
        self.save_manager=helpers.SaveManager()
        self.foods_file=self.save_manager.read_file(config.FOODS_PATH)

    def update_crops(self):
        ...


    def is_crop_day_passed(self,crop,current_time):
        crop_planted_time=current_time-crop["plant_time"]
        if crop_planted_time>0 and crop_planted_time%config.DAY_PERIOD==0:
            return True
        return False


    def grow_crop(self):
        ...


    def calculate_newly_ready(self,crop):
        deviation=self.foods_file[crop["food"]]["deviation"]
        min_growth_time=crop["plant_time"]-deviation
        max_growth_time=crop["plant_time"]+deviation
        unripe=crop["amount"]-crop["ready"]
        if unripe<=0 or crop["elapsed_days"]<min_growth_time:
            return 0
        elif   crop["elapsed_days"]>=max_growth_time:
            return unripe
        else:  
            progress= (crop["elapsed_days"]-min_growth_time)/(max_growth_time-min_growth_time)# deviation*2
            progress=self.general.limit_value(progress,0,1)
            probability=self.general.growth_curve(progress)
            return self.general.calculate_amount(unripe,probability)
