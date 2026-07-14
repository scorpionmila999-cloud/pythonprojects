i=0
count_total_people = 0
current_birtn_year = 0
count_people_before_1985 = 0
count_people_after_1990 = 0

count_total_people = int(input("Введите кол-во людей в группе: "))

while i < count_total_people:
     i += 1

     current_birtn_year = int(input( f"Введите год рождения {i} человека"))

     if current_birtn_year< 1985:
          count_people_before_1985 +=1
     elif current_birtn_year > 1990:
          count_people_after_1990 +=1
print(f"Кол-во людей родившихся до 1985 = {count_people_before_1985}")  
print (f"rjk-dj k.ltq hjlbdib[cz gjckt 1990 = {count_people_after_1990}")       
          

  