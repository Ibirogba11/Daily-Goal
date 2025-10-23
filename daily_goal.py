goals = {}

def addName():
    name = input("Input your name (or type 'done' to stop): ")
    if name.lower() == "done":
        return None
    goals[name] = []
    return name

def addGoal(name):
    while True:
        goal = input(f"Input a goal for {name} (or type 'done' to finish): ")
        if goal.lower() == "done":
            break
        goals[name].append(goal)
        print("Goal successfully added!")

while True:
    name = addName()
    if name is None:
        break
    addGoal(name)

print("\nAll goals:", goals)
