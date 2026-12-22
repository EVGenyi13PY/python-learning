tasks = []

while True:
    user_input = input("Введи задачу (или 'выход' для завершения): ")
    if user_input.lower() in ("выход", "exit"):
        break
    tasks.append(user_input)

print("\nТвой список задач:")
for item in tasks:
    print(f"- {item}")
