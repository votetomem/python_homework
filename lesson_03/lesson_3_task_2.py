from smartphone import Smartphone

smartphone1 = Smartphone("Apple", "Iphone 13", "+79994561223")
smartphone2 = Smartphone("Samsung", "A23", "+79998521554")
smartphone3 = Smartphone("Xiaomi", "Redmi 10", "+79817894556")
smartphone4 = Smartphone("Honor", "x8a", "+79991478569")
smartphone5 = Smartphone("Huawei", "nova 15", "+79991594886")


catalog = [smartphone1, smartphone2, smartphone3, smartphone4, smartphone5]


for smartphone in catalog:
    print(f"{smartphone.brand} - {smartphone.model} - {smartphone.number}")
