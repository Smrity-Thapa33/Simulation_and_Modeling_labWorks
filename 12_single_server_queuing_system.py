# Single Server Queue Simulation (M/M/1)

import random

def single_server_queue():

    n = int(input("Enter number of customers: "))
    mean_inter = float(input("Enter mean inter-arrival time: "))
    mean_service = float(input("Enter mean service time: "))

    arrival_time = 0
    service_end = 0
    total_wait = 0
    total_idle = 0
    total_service = 0

    # Table Header
    print("\n{:<5}{:<10}{:<10}{:<8}{:<12}{:<11}{:<10}{:<8}".format(
        "Cust", "InterArr", "Arrival", "Wait", "ServStart",
        "ServTime", "ServEnd", "Idle"))

    print("-" * 75)

    for i in range(1, n+1):

        inter_arrival = random.expovariate(1.0 / mean_inter)
        arrival_time += inter_arrival

        service_time = random.expovariate(1.0 / mean_service)
        total_service += service_time

        if arrival_time >= service_end:
            idle = arrival_time - service_end
            total_idle += idle
            service_start = arrival_time
            wait = 0
        else:
            service_start = service_end
            wait = service_start - arrival_time
            total_wait += wait
            idle = 0

        service_end = service_start + service_time

        # Formatted row output
        print(f"{i:<5}{inter_arrival:<10.3f}{arrival_time:<10.3f}{wait:<8.3f}"
              f"{service_start:<12.3f}{service_time:<11.3f}"
              f"{service_end:<10.3f}{idle:<8.3f}")

    # Performance Measures
    avg_wait = total_wait / n
    avg_service = total_service / n
    throughput = n / service_end
    utilization = ((service_end - total_idle) / service_end) * 100

    print("\n--- Performance Measures ---")
    print(f"Average Waiting Time   : {avg_wait:.4f}")
    print(f"Average Service Time   : {avg_service:.4f}")
    print(f"Total Idle Time        : {total_idle:.4f}")
    print(f"Server Utilization     : {utilization:.2f}%")
    print(f"Throughput             : {throughput:.4f} customers/min")


# Run the simulation
single_server_queue()