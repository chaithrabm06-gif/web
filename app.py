# Welcome App - Get name and to-do list with time allocation

# Ask for name
name = input("What is your name? ")

# Greet the user
print(f"\nHello, {name}! Welcome! 👋")

# Ask for 5 tasks
print(f"\nHi {name}, let's build your to-do list with timing!")
print("Enter 5 tasks:\n")

todo_list = []
total_hours = 0

for task_number in range(1, 6):
    task = input(f"Task {task_number}: ")
    
    # Determine hours based on task content
    if "binging" in task.lower():
        hours = 4
    else:
        hours = 1
    
    todo_list.append({"task": task, "hours": hours})
    total_hours += hours

# Display the to-do list with timing
print(f"\n{'='*50}")
print(f"{name}'s Scheduled To-Do List:")
print(f"{'='*50}")

for i, item in enumerate(todo_list, 1):
    print(f"{i}. {item['task']}")
    print(f"   ⏱️  Time Allocated: {item['hours']} hour(s)")

print(f"{'='*50}")
print(f"Total Time: {total_hours} hours")
print(f"{'='*50}\n")
