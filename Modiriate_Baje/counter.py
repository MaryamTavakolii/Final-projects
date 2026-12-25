





def counters(num_counters=5):
    counters = [0] * num_counters
    print(counters,"baje amade hastand!")


def Available_Counter(counters):
    counter_index = counters.index(min(counters))
    print("Available counter:", counter_index + 1)


def Taqire_Zamane_counter(counters, counter_index, finish_time):
    counters[counter_index] = finish_time
    print("zaman azad shodane baje shomare",counter_index+1,"taghir kard:",finish_time)
    
