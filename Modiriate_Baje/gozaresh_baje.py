





import random

def Gozaresh_Bajeha():

    num_customers = 28
    num_counters = 5

    counters = [0] * num_counters
    waiting_times = []

    for customer in range(1, num_customers + 1):

        service_time = random.randint(3, 8)

        counter_index = counters.index(min(counters))

        waiting_time = max(0, counters[counter_index])
        waiting_times.append(waiting_time)

        counters[counter_index] += service_time

    print("\n------- GOZARESH BAJE HAYE BANK -------")
    print("Tedade moshtari ha:", num_customers)
    print("Tedade baje ha:", num_counters)
    print("Minimum zaman entezar:", min(waiting_times))
    print("Maximum zaman entezar:", max(waiting_times))
    print("Miangine zaman entezar:",
          sum(waiting_times) // len(waiting_times))