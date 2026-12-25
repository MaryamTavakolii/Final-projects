





import random
from customer import*
from counter import*

def Shabih_Saz():

    num_customers = 28
    num_counters = 5

    counters = [0] * num_counters
    waiting_times = []

    for customer in range(1, num_customers + 1):

        zamane_vorode_moshtari = 0
        service_time = random.randint(3, 8)

        counter_index = counters.index(min(counters))

        waiting_time = max(0, counters[counter_index] - zamane_vorode_moshtari)

        waiting_times.append(waiting_time)

        finish_time = counters[counter_index] + service_time
        counters[counter_index] = finish_time

        print("Moshtari shomare:", customer)
        print("Shomare baje:", counter_index + 1)
        print("Modat zamane khedmat:", service_time)
        print("Zamane entezar:", waiting_time)
        print("-----------------------------------")