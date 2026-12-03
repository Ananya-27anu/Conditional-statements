#Part 1:Ask today's temp
temperature=int(input("Enter today's temperature in Celsius: "))

#Part 2: Decide between shirt or jacket
if temperature < 20:
    outfit ="jacket"
    print("It is cold today")
    print("Wear a", outfit)
else:
    outfit ="shirt"
    print("It is warm today")
    print("Wear a", outfit)

    #Part 3: Ask if its raining
    is_raining=input("Is it raining today? (yes/no): ")

    #Part 4:Add an umbrella only if its raining
    if is_raining== "yes":
        print("Bring an umbrella!")

#Part5:Ask for the wind speed
wind_speed=int(input("Enter today's wind speed in km/h: "))

#Part 6:wind breaker needed or no
if wind_speed > 30:
   needs_windbreaker ="yes"
   print("It is windy today")
   print("wear a windbreaker over your", outfit)
else:
    needs_windbreaker = "no"
    print("It is calm today")
    print("No windbreaker needed , just wear your", outfit)

    #Part 7:Any puddles on ground
    has_puddles=input("Are there any puddles on the ground? (yes/no): ")

    #Part 8:BOOTS OR SNEAKERS
    if has_puddles=="yes":
        shoes="boots"
        print("the ground is wet.")
        print("wear your", shoes)
    else:
        shoes="sneakers"    
        print("the ground is dry")
        print("wear your", shoes)

        #part 9:message always prints
print("")
print("weather check complete!")

        #Part 10:final outfit summary
print("===Weather outfit picker===")
print("temperature:", temperature)
print("outfit choosen:",outfit)
print("raining:",is_raining)
print("windbreaker needed;", needs_windbreaker)
print("shoes choose:",shoes)
print("=============================")
        
