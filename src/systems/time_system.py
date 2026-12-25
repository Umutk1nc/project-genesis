import config
import growth_system


class TimeManager:
    def __init__(self):
        self.growth_manager=growth_system.GrowthManager()


    def time_loop(self,save_file):
        hour=save_file["time_system"]["hour"]
        if hour%24<6:
            save_file["time_system"]["day_loop"]="Night"
        elif hour%24<12:
            save_file["time_system"]["day_loop"]="Morning"
        elif hour%24<18:
            save_file["time_system"]["day_loop"]="Afternoon"
        else:
            save_file["time_system"]["day_loop"]="Evening"
            
            
        
    def pass_hour(self,save_file):
        save_file["time_system"]["hour"]+=1
        if save_file["time_system"]["hour"]>=config.DAY_PERIOD:
            save_file["time_system"]["hour"]=0
            save_file["time_system"]["day"]+=1
        self.time_loop(save_file)
        self.growth_manager.update_crops(save_file)
