frequencies = [88.5, 101.5, 162.4, 212.3, 433.9]

for freq in frequencies:
    if freq >= 88 and freq <= 108:
        print(freq, "is in the FM radio band")
    else:
        print(freq, "is NOT in the FM radio band")