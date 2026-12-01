#Campus Event Registration program

Name = input("Enter participant name: ")
Participant_Type = input("Enter s for student, e for employee, or g for guest: ")
Day = int(input("Enter registration day (1-7): "))
Workshop = input("Attend the optional workshop (y/n)? ")
Evening_Session = input("Attend the evening session (y/n)? ")

#Determine the Base Registration Fee

if Participant_Type == "s":
    Typename = 'Student'
    Base_Fee = 45.00
elif Participant_Type == "e":
    Typename = 'Employee'
    Base_Fee = 70.00
else :
    Typename = 'Guest'
    Base_Fee = 95.00

#Determine Early-Registration Discount

if Participant_Type == 's' and (Day == 1 or Day == 2):
    discount = Base_Fee * 0.20
elif Participant_Type == 'e' and (Day == 1 or Day == 2 or Day == 3):
    discount = Base_Fee * 0.10
else :
    discount = Base_Fee * 0.00

#Determine the Workshop Fee
if Workshop == "y":
    Workshop_Fee  = 30.00
else :
    Workshop_Fee = 0.00

#Determine the Evening parking Fee
if Evening_Session == "y":
    if Workshop == "y" and (Participant_Type == "s" or Participant_Type == "e"):
        Parking_Fee = 0.00
elif Evening_Session == "y":
        Parking_Fee = 12.00
else:
        Parking_Fee = 0.00

#Calculate Final Registration Cost
Final_Cost = Base_Fee + Workshop_Fee + Parking_Fee

#Determine The Registration Category
if Final_Cost <= 60.00:
   Category = "Budget Registration"
elif Final_Cost <= 100.00:
    Category = "Standard Registration"
else:
    Category = "Premium Registration"

#Output
print("Participant: ",Name)
print("Participant Type: ",Typename)
print("Base Registration Fee: $", format (Base_Fee, ".2f"))
print("Early-registration Discount: $",format (discount, ".2f"))
print("Workshop Fee: $", format (Workshop_Fee, ".2f"))
print ("Evening Parking Fee: $", format (Parking_Fee, ".2f"))
print("Final Registration cost: $", format (Final_Cost))
print("Registration Category:", Category)