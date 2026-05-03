tasks = [
    ["Program Logic / Coding", 6],
    ["UI / Output Formatting", 3],
    ["Testing & Debugging", 2],
    ["Documentation / README", 2],
    ["Presentation Slides", 2]
]

project = input("Enter project title: ")
group = input("Enter group name: ")

print("\nAvailable Task Types:")
print("----------------------------------")
for i in range(len(tasks)):
    print(f"{i+1}. {tasks[i][0]} ({tasks[i][1]} hrs)")
print("----------------------------------")

records = []
earned_points = 0

for i in range(1, 5):
    print(f"\nAssignment #{i}")
    choice = int(input("Choose task number (0 to skip): "))

    if choice == 0:
        continue

    if 1 <= choice <= 5:
        name = input("Assigned member: ")
        status = input("Status (done/pending): ").strip().lower()

        
        pts = 2 if status == "done" else 1

        # Save data
        records.append([
            tasks[choice - 1][0],
            tasks[choice - 1][1],
            name,
            status,
            pts
        ])

        earned_points += pts

# Compute results
task_count = len(records)
max_points = task_count * 2
progress = int((earned_points / max_points) * 100) if task_count > 0 else 0

# Status label
if progress >= 75:
    label = "PROJECT READY!"
elif progress >= 50:
    label = "ON TRACK."
else:
    label = "NEEDS MORE WORK!"

# Output
print("\n==========================================")
print(f"{project.upper()} | TASK SUMMARY")
print("==========================================")
print(f"Group: {group}")
print("------------------------------------------")

for i in range(task_count):
    t = records[i]
    print(f"{i+1}. {t[0]} - {t[1]} hrs")
    print(f"   Member : {t[2]}")
    print(f"   Status : {t[3]}")
    print(f"   Score  : {t[4]}/2")

print("------------------------------------------")
print(f"Total Points : {earned_points}/{max_points}")
print(f"Completion   : {progress}%")
print(f"Result       : {label}")
print("==========================================")