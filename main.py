from abc import ABC, abstractmethod

#inheritance
def SmartWatchApplication():
    class Device:
        def __init__(self, percentage):
            self.percentage = percentage
        def battery(self, Percentage):
            print("Battery Status:", self.percentage)

    class SmartWatch(Device):
        def blutooth(self):
            print("Blutooth Status connected")
    class Fitnesswatch(Device):
        def steps(self):
            print("Not reached the targeted: left 250")
    s = SmartWatch(80)
    s.blutooth()
    f = Fitnesswatch(90)
    f.steps()

def VehicleMileageCalculator():
    class Vehicle:
        def show_type(self):
            print("Vehicle Information")

    class Bike(Vehicle):
        def mileage(self):
            print("Mileage: 55 km/l")

    class Car(Vehicle):
        def mileage(self):
            print("Mileage: 18 km/l")

    class Truck(Vehicle):
        def mileage(self):
            print("Mileage: 8 km/l")

    vehi = [Bike(),Car(),Truck()]
    for vehicle in vehi:
        vehicle.show_type()
        vehicle.mileage()

def ELearningPlatform():
    class Course:
        def show_platform(self):
            print("E-Learning Platform")

    class VideoCourse(Course):
        pass

    class LiveCourse(Course):
        pass

    class RecordedCourse(Course):
        pass

    courses = [VideoCourse(),LiveCourse(),RecordedCourse()]
    for course in courses:
        course.show_platform()

def SocialMediaApplication():
    class SocialMedia:
        def login(self):
            print("User Logged In")

    class Instagram(SocialMedia):
        pass

    class Facebook(SocialMedia):
        pass

    class LinkedIn(SocialMedia):
        pass

    user = Instagram()
    user.login()

#Polymorphism
def OnlinePaymentGateway():
    class UPI:
        def pay(self, amount):
            print("Paid ₹", amount, "using UPI")

    class CreditCard:
        def pay(self, amount):
            print("Paid ₹", amount, "using Credit Card")

    class DebitCard:
        def pay(self, amount):
            print("Paid ₹", amount, "using Debit Card")

    payments = [UPI(), CreditCard(), DebitCard()]

    amount = 1000

    for payment in payments:
        payment.pay(amount)

def FoodOrderingApp():
    class Pizza:
        def calculate_price(self):
            return 250

    class Burger:
        def calculate_price(self):
            return 180

    class Sandwich:
        def calculate_price(self):
            return 120

    foods = [Pizza(), Burger(), Sandwich()]

    for food in foods:
        print("Price: ₹", food.calculate_price())

def MobileRechargeSystem():
    class Prepaid:
        def calculate_bill(self):
            print("Recharge Amount: ₹299")

    class Postpaid:
        def calculate_bill(self):
            print("Monthly Bill: ₹899")

    plans = [Prepaid(), Postpaid()]

    for plan in plans:
        plan.calculate_bill()

def MovieRecommendationEngine():
    class Action:
        def recommend(self):
            print("Watch Mission Impossible")

    class Comedy:
        def recommend(self):
            print("Watch Home Alone")

    class Horror:
        def recommend(self):
            print("Watch The Conjuring")

    genres = [Action(), Comedy(), Horror()]

    for genre in genres:
        genre.recommend()

def GPSNavigationSystem():
    class Car:
        def route(self):
            print("Fastest Highway Route")

    class Bike:
        def route(self):
            print("Short City Route")

    class Walking:
        def route(self):
            print("Pedestrian Route")

    routes = [Car(), Bike(), Walking()]

    for r in routes:
        r.route()

def FitnessTrackingApplication():
    class Walking:
        def calories(self):
            print("Calories Burned: 100")

    class Running:
        def calories(self):
            print("Calories Burned: 250")

    class Cycling:
        def calories(self):
            print("Calories Burned: 180")

    activities = [Walking(), Running(), Cycling()]

    for activity in activities:
        activity.calories()

def TicketReservationPortal():
    class Bus:
        def fare(self):
            print("Bus Fare: ₹500")

    class Train:
        def fare(self):
            print("Train Fare: ₹800")

    class Flight:
        def fare(self):
            print("Flight Fare: ₹4500")

    tickets = [Bus(), Train(), Flight()]

    for ticket in tickets:
        ticket.fare()

def CameraApplication():
    class FrontCamera:
        def capture(self):
            print("Front Camera Selfie Captured")

    class RearCamera:
        def capture(self):
            print("Rear Camera Photo Captured")

    class WideAngleCamera:
        def capture(self):
            print("Wide Angle Photo Captured")

    cameras = [FrontCamera(), RearCamera(), WideAngleCamera()]

    for camera in cameras:
        camera.capture()

def FileConvertorTool():
    class PDFConverter:
        def convert(self):
            print("Converted to PDF")

    class WordConverter:
        def convert(self):
            print("Converted to Word")

    class ImageConverter:
        def convert(self):
            print("Converted to Image")

    files = [PDFConverter(), WordConverter(), ImageConverter()]

    for file in files:
        file.convert()

#Encapsulation
def StreamingPlatform():
    class User:
        def __init__(self, plan):
            self.__plan = plan

        def access_content(self):
            if self.__plan == "Premium":
                print("Premium Content Access")
            else:
                print("Free Content Access")

    free_user = User("Free")
    premium_user = User("Premium")

    free_user.access_content()
    premium_user.access_content()

def DigitalWalletApplication():
    class Wallet:
        def __init__(self):
            self.__balance = 5000

        def show_balance(self):
            print("Balance: ₹", self.__balance)

    wallet = Wallet()
    wallet.show_balance()

#Abstraction
def WeatherMonitoringApplication():
    class WeatherStation(ABC):
        @abstractmethod
        def read_data(self):
            pass

    class TemperatureSensor(WeatherStation):
        def read_data(self):
            print("Temperature: 30°C")

    class HumiditySensor(WeatherStation):
        def read_data(self):
            print("Humidity: 75%")

    t = TemperatureSensor()
    h = HumiditySensor()

    t.read_data()
    h.read_data()

def SmartHomeDevices():
    class Device(ABC):
        @abstractmethod
        def turn_on(self):
            pass
        @abstractmethod
        def turn_off(self):
            pass

    class Fan(Device):
        def turn_on(self):
            print("Fan ON")

        def turn_off(self):
            print("Fan OFF")

    fan = Fan()
    fan.turn_on()
    fan.turn_off()

def OnlineQuizPlatform():
    class Quiz(ABC):
        @abstractmethod
        def evaluate(self):
            pass

    class MCQQuiz(Quiz):
        def evaluate(self):
            print("MCQ Evaluated")

    class CodingQuiz(Quiz):
        def evaluate(self):
            print("Code Evaluated")

    quiz = CodingQuiz()
    quiz.evaluate()

def NotificationSystem():
    class Notification(ABC):

        @abstractmethod
        def send(self):
            pass

    class Email(Notification):
        def send(self):
            print("Email Sent")

    class SMS(Notification):
        def send(self):
            print("SMS Sent")

    class Push(Notification):
        def send(self):
            print("Push Notification Sent")

    email = Email()
    email.send()

def AIAssistantApplication():
    class Assistant(ABC):
        @abstractmethod
        def respond(self):
            pass
        @abstractmethod
        def analyze(self):
            pass
        @abstractmethod
        def generate_output(self):
            pass

    class ChatAssistant(Assistant):

        def respond(self):
            print("Responding to chat")

        def analyze(self):
            print("Analyzing text")

        def generate_output(self):
            print("Generating chat response")

    chat = ChatAssistant()

    chat.respond()
    chat.analyze()
    chat.generate_output()

while True:
    options = ['Smart Watch Application',
               'Online Payment Gateway',
               'Food Ordering App',
               'Vehicle Mileage Calculator',
               'Streaming Platform',
               'Mobile Recharge System',
               'Weather Monitoring Application',
               'Smart Home Devices',
               'E-Learning Platform',
               'Movie Recommendation Engine',
               'GPS Navigation System',
               'Social Media System',
               'Online Quiz Platform',
               'Fitness Tracking Application',
               'Ticket Reservation Portal',
               'Digital Wallet Application',
               'Camera Application',
               'Notification System',
               'File Convertor Tool',
               'AI Assistant Application'
    ]
    enterTask =input("Want to see the tasks list (y/n):")
    if enterTask == 'y':
        for i in range(20):
            print(i+1, ':' ,options[i])

        Task = input('Enter Task Number: ')
        print(f"The slected task is: {options[int(Task) - 1]}")
        if Task == '1':
            SmartWatchApplication()
        if Task == '2':
            OnlinePaymentGateway()
        if Task == '3':
            FoodOrderingApp()
        if Task == '4':
            VehicleMileageCalculator()
        if Task == '5':
            StreamingPlatform()
        if Task == '6':
            MobileRechargeSystem()
        if Task == '7':
            WeatherMonitoringApplication()
        if Task == '8':
            SmartHomeDevices()
        if Task == '9':
            ELearningPlatform()
        if Task == '10':
            MovieRecommendationEngine()
        if Task == '11':
            GPSNavigationSystem()
        if Task == '12':
            SocialMediaApplication()
        if Task == '13':
            OnlineQuizPlatform()
        if Task == '14':
            FitnessTrackingApplication()
        if Task == '15':
            TicketReservationPortal()
        if Task == '16':
            DigitalWalletApplication()
        if Task == '17':
            CameraApplication()
        if Task == '18':
            NotificationSystem()
        if Task == '19':
            FileConvertorTool()
        if Task == '20':
            AIAssistantApplication()
    else:
        exit()




