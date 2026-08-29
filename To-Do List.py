print("=====================================")
print("              TO-DO LIST")
print("=====================================")



tasks=["creating a project","in python"]
new_tasks=input("Enter a tasks:")

tasks.append(new_tasks)

print(tasks)

for i,tasks in enumerate(tasks,1):
    print(i,tasks)
