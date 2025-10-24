from datetime import datetime

class CommonMethods:

    @staticmethod
    def get_formatted_date():
        
        # Method to return a formatted date (DD_MM)
        today = datetime.today()
        return today.strftime("%d_%m")

    @staticmethod
    def get_local_time():
        
        # Method to return the local time (HH_MM_SS)
        today = datetime.today()
        return today.strftime("%H_%M_%S")
