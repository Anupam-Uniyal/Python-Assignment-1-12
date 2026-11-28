# Q46: Accept five subject marks and display total
total = 0
for i in range(5):
    mark = float(input("Enter marks for subject " + str(i + 1) + ": "))
    total = total + mark
print("Total marks =", total)
