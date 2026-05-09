total_bill = int(input("Enter an integer total_bill: "))
is_member = str(input("Enter an is_member yes or no: "))


if(total_bill >= 1000 and is_member == "yes"):
    result = total_bill - (total_bill * 0.1)
    print(result)

elif(total_bill >= 1000 and is_member == "no"):
    result = total_bill - (total_bill * 0.05)
    print(result)

else:
    print("No discount", total_bill)
