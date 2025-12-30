print("hey welcome to trip calculator")
bill= input("what is the total bill?")
tip= input("how much % of tip do u wanna pay")
tip=int (tip)
bill=float(bill)
amt = (100+tip)/100*bill
ppl=input("how many people")
ppl=int(ppl)

print(f"each person will pay{(round((amt/ppl),2))}")

