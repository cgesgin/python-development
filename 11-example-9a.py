
first_name = input("ilk adınızı giriniz: ")
last_name = input("soyadınızı giriniz: ")

lesson = input("ders adını giriniz:")

exam1 = int(input("1. sınav notunuzu giriniz: "))
exam2 = int(input("2. sınav notunuzu giriniz: "))

def calculate_average(exam1, exam2):
    average = (exam1 + exam2) / 2
    if average >= 50:
        print(f"{first_name}, {lesson} dersinden geçtiniz. Ortalama notunuz: {average}")
    else:
        print(f"{first_name}, {lesson} dersinden kaldınız. Ortalama notunuz: {average}")


calculate_average(exam1, exam2)