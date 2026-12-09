import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

charts = Path('charts')

plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker='o')
plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True)
plt.savefig(charts / "01_library.png")
plt.close()

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

plt.figure(figsize=(8, 5))
bars = plt.bar(courses, students)
plt.title("Запись на факультативы")
plt.xlabel("Факультатив")
plt.ylabel("Студенты, чел.")
plt.ylim(0, 40)
plt.bar_label(bars)

plt.savefig(charts / "02_courses.png")
plt.close()

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.figure(figsize=(8, 5))
plt.hist(travel_minutes, bins=6, edgecolor='black') 
plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин")
plt.ylabel("Число студентов")
plt.grid(axis='y') 
plt.savefig(charts / "03_travel_time.png")
plt.close()
