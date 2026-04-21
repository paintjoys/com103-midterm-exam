room_monitor = input("Room monitor name: ")
room_number = input("Room number: ")

print(" ")

chores = {
    1: "Sweeping / Mopping   [Daily]",
    2: "Dishwashing                    [After meals]",
    3: "Taking Out Trash           [Every other day]",
    4: "Cleaning Bathroom      [Weekly]",
    5: "Buying Groceries           [Weekly]"
}

assigned_chores = []

print("=" * 50)
print(" DORM ROOM -- CHORE LIST")
print("=" * 50)
for num, chore in chores.items():
    print(f" {num}. {chore}")
print("=" * 50)

chore_inputs = []
for i in range(1, 5):
    print(f"\n--- CHORE {i} ---")
    chore_num = int(input("Chore number (0 to skip): "))

    if chore_num == 0:
        print()
        continue
    else:
        roommate = input("Roommate name: ")
        status = input("Status (done/not done): ")
        chore_inputs.append({
            'chore_num': chore_num,
            'roommate': roommate,
            'status': status
        })
completed = 0
total_assigned = len(chore_inputs)

for chore in chore_inputs:
    if chore['status'].lower() == "done":
        completed += 1

if total_assigned > 0:
    completion_rate = (completed / total_assigned) * 100
    completion_rate_int = int(completion_rate)
else:
    completion_rate_int = 0

if completion_rate_int == 100:
    room_status = "ALL DONE!"
elif completion_rate_int >= 50:
    room_status = "ALMOST THERE!"
else:
    room_status = "NEEDS WORK"

print("\n" + "=" * 45)
print(" ROOM " + room_number + " -- WEEKLY CHORE REPORT")
print("=" * 45)
print(f"Room Monitor : {room_monitor}")
print("-" * 45)

for idx, chore in enumerate(chore_inputs, 1):
    print(f"[{idx}] {chores[chore['chore_num']]}")
    print(f" Roommate : {chore['roommate']}")
    print(f" Status : {chore['status']}")
    print()

print("-" * 45)
print(f"Completed : {completed} out of {total_assigned} assigned")
print(f"Completion Rate: {completion_rate_int}%")
print(f"Room Status : {room_status}")
print("=" * 45)