import config


class TimeManager:
    def __init__(self):
        pass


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

    def get_total_hours(self,save_file):#maybe to transfer helpers.py
        return save_file["time_system"]["day"]*config.DAY_PERIOD+save_file["time_system"]["hour"]