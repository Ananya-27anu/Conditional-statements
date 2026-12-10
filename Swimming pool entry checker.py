#Swimming pool entry checker
print("====Swimming Pool Entry Checker====")
print("Answer 3 quick questions")

age = int(input("How old are you? "))
can_swim = input("Can you swim 25 metres? (yes/no) ").strip().lower()
adult_here = input("Is an adult with you? (yes/no) ").strip().lower()

print()
print("===Entry decision===")
print("-" * 32)

#Part 1: Choosing the age
if age < 4:
    print("Age group: Toddler")
elif age < 12:
    print("Age group: Child")
elif age <18:
    print("Age group: Teen")   
else:
    print("Age group: Adult") 

#Part 2: Deep pool entry
if can_swim == "yes" and adult_here == "yes":
    print("Deep pool  : Allowed - you can swim and an adult is present")

if age  < 12 or can_swim =="no":
    print(" Shallow end : Stay in the shallow end today")   

#Part 3: Lifeguard presence
if not adult_here =="yes":
    print("Reminder :No adult with you - tell the lifeguard")
    