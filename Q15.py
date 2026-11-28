# Q15: Total and average of five subject marks
marks = []
for i in range(5):
    mark = float(input("Enter marks for subject " + str(i + 1) + ": "))
    marks.append(mark)
total = sum(marks)
average = total / 5
print("Total marks =", total)
print("Average marks =", average)
