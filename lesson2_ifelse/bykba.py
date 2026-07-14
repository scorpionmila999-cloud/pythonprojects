import sys 

symbol = input("введите любой символ с клавиатуры: ")



if len(symbol)>1:
    print("ошибка")
    sys.exit
if symbol >= "a" and symbol <= "z" or symbol >= "A" and symbol <= "Z":
    print("это английская буква")
    if symbol >= "a" and symbol <= "z":
        print("маленько")
    else:
        print("больша")

elif symbol >= "0" and symbol <= "9":
    print("это цифра")
    if ord(symbol) % 2 == 0:
     print( "чет")
    else:
        print("нечет")
else:
    print("это неизвестный символ")
