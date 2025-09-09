from datetime import datetime,date

current_datetime = datetime.now()
current_datetime_date = current_datetime.date()
newYear_date = date(2026,1,1)

difference = newYear_date - current_datetime_date
days_difference = difference.days

print(f"Осталось до Нового года {days_difference} дней")