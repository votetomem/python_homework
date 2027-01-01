from adress import Adress
from mailing import Mailing

to_adress = Adress("190000", "Санкт-Петербург", "Невский проспект", "28", "15")
from_adress = Adress("101000", "Москва", "Тверская улица", "7", "42")

mailing = Mailing(to_adress, from_adress, 350, "TRACK1234567890")

print(
    f"Отправление {mailing.track} из {mailing.from_adress.index}, "
    f"{mailing.from_adress.city}, {mailing.from_adress.street}, "
    f"{mailing.from_adress.house} - {mailing.from_adress.flat} "
    f"в {mailing.to_adress.index}, {mailing.to_adress.city}, "
    f"{mailing.to_adress.street}, {mailing.to_adress.house} - "
    f"{mailing.to_adress.flat}. Стоимость {mailing.cost} рублей."
)
