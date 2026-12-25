





import random
import math


def Service_time():
    service_time = random.randint(3, 8)
    print("modat zaman khedmat be moshtari:", service_time)


def calculate_waiting_time(counter_time, zamane_vorode_moshtari):
    waiting_time = max(0, counter_time - zamane_vorode_moshtari)
    print("Zaman entezare  moshtari:", waiting_time)


def calculate_floor_ceil(waiting_time):
    minimum = math.floor(waiting_time)
    maximum = math.ceil(waiting_time)

    print("Minimum zaman entezar :", minimum)
    print("Maximum zaman entezar :", maximum)