bill = float(input("please enter your total bill amount : "))
people = int(input("please enter numbers of peaple : "))
tip_percent = float(input("please enter tip"))
if people <= 0 :
	print("error message")
else:
	tip = bill * tip_percent/100
	total = bill + tip
	share = total/people
	print(f"Tip :{tip}\nTotal :{total}\nshare :{share}")
