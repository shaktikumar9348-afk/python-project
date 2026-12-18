unit= int(input("enter the number of units consumed:"))
bill=0
if unit<=100:
    bill=unit*2
elif unit<=200:
    bill=100*2-(unit - 100)*3
else:
    bill=100*2+100*3-(unit-200)*3
print(f"the total bill is:{bill}")