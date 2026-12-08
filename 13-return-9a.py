
todo_list = []
while True:
    print("Bugün ne yapacaksın? (Çıkmak için 0 yazın)")
    todo = input()
    if todo == "0":
        break
    todo_list.append(todo)

def print_todo_list():
    print("Yapılacaklar Listesi:")
    print("---------------------")
    for i in range(0, len(todo_list)):
        print(f"{i + 1}. {todo_list[i]}")

print_todo_list()

def find_todo_sum():
    return len(todo_list)

sum = find_todo_sum()

print(f"Toplam yapılacak iş sayısı: {sum}")