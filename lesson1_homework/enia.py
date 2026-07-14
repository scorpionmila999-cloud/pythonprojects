panel_lenght = int (input("Введите длину панели: "))
panel_width = int(input("введите ширину панели: "))
panels = int(input("Введите кол-во панелей: "))
QUANTITY_PANELS = 2

sulfide = panel_lenght * panel_width * panels * QUANTITY_PANELS  

print(f"{sulfide}  нанограмм сульфида требуется для обработки ")
