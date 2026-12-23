scores = {"Aarav": 85, "Diya": 92, "Kabir": 76, "Meera": 88, "Rohan": 69}

total = 0
top_name = ""
top_score = -1

for name, score in scores.items():
    total += score
    if score > top_score:
        top_name = name
        top_score = score

average = total / len(scores)
print(f"Class average: {average:.2f}")
print(f"Top scorer: {top_name} ({top_score})")

# Look up students until the user types 'quit'
while True:
    search = input("\nEnter a student name (or 'quit'): ").strip().title()
    if search == "Quit":
        break
    if search in scores:
        print(f"{search} scored {scores[search]}")
    else:
        print("Student not found.")
