name = input("Name: ")
marks = [int(input(f"Mark {i+1}: ")) for i in range(3)]
avg = sum(marks) / len(marks)
print(name, "average:", round(avg, 2))
print("Pass" if avg >= 50 else "Practise more")
