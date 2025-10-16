"""Create variables of different data types ans display them.
"""

def main():
    # String (str)
    Instance_type = 't2.micro'
    message = "My intances are of types: "


    # Integer (int)
    num_of_instances = 5
    hours_running = 10

    print( f"{message} {Instance_type}. I have {num_of_instances} of them and they have been running {hours_running} hours.")


    # Boolean (bool)
    instances_running = True 
    #print(f"Are my intances running? {instances_running}. ")
    #print(f"My variable is of type: {type(instances_running)}")

# Floating point number (float)
    instances_cost_per_hour = 0.25 # USD
    print(F"The price of running them per instance per hour is {instances_cost_per_hour} USD.")


if __name__ =='__main__':
    main()