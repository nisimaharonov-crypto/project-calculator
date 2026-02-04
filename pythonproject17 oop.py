class  CleanerRobot:
    def __init__(self, name, price,battery,suction_power):
        self.__name = name
        self.__price =price
        self.__battery = battery
        self.__suction_power = suction_power
    def clean(self,room):
        if self.__battery < 10:
            return ("battery_low")
        else:
            return f"STATUS | {room} | battery={self.battery}"


class SecurityRobot:
    def __init__(self, model, price,battery,camera_quality):
        self.__model = model
        self.__price = price
        self.__battery = battery
        self.__camera_quality = camera_quality

    def scan(self, area):
        if self.battery < 15:
            return "BATTERY_LOW"
        self.battery -= 15
        if area == "restricted":
            return "ALERT"
        else:
            return f"STATUS | {area} | battery={self.battery}"



class DeliveryRobot:
    def __init__(self, model,battery,max_load_kg):
        self.__model = model
        self.__battery = battery
        self.__max_load_kg = max_load_kg

    def deliver(self, address, weight_kg):
        if weight_kg > self.max_load_kg:
            return "OVERLOAD"


        if self.battery < 20:
            return "BATTERY_LOW"


        self.battery -= 20
        return f"DELIVERED to {address}"

    def report_status(self):
        return f"STATUS | {self.model} | battery={self.battery}"

class GuideRobot:
    def __init__(self, model,price,languages):
        self.__model = model
        self.__price = price
        self.__languages = []

    def speak(self, text, lang):
        if lang not in self.languages:
            return "LANG_NOT_SUPPORTED"
        return f"{lang}: {text}"

guide = GuideRobot("G-One", 2000, ["Hebrew", "English"])