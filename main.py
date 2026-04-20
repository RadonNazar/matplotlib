import matplotlib.pyplot as plt


# Завдання 1
months = ['Січ', 'Лют', 'Бер', 'Кві', 'Тра', 'Чер']
plan_sales = [200, 230, 260, 280, 300, 320]
fact_sales = [190, 240, 250, 290, 310, 330]

plt.figure(figsize=(9, 5))
plt.plot(months, plan_sales, marker='o', linewidth=2, label='План')
plt.plot(months, fact_sales, marker='s', linewidth=2, label='Факт')
plt.title('Планові та фактичні продажі за місяцями')
plt.xlabel('Місяці')
plt.ylabel('Продажі')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.4)


# Завдання 2
ages = [
    18, 19, 20, 21, 22, 23, 24, 25, 26, 27,
    28, 29, 30, 31, 32, 33, 34, 35, 36, 37,
    22, 24, 26, 28, 30, 32, 34, 36, 38, 40,
    19, 21, 23, 25, 27, 29, 31, 33, 35, 37,
    20, 22, 24, 26, 28, 30, 32, 34, 36, 38,
    41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
    25, 27, 29, 31, 33, 35, 37, 39, 41, 43,
    18, 20, 22, 24, 26, 28, 30, 32, 34, 36,
    45, 44, 42, 40, 38, 36, 34, 32, 30, 28,
    52, 54, 56, 58, 60, 48, 46, 44, 42, 40,
]
average_age = sum(ages) / len(ages)

plt.figure(figsize=(9, 5))
plt.hist(ages, bins=10, color='skyblue', edgecolor='black')
plt.axvline(average_age, color='red', linestyle='--', linewidth=2, label=f'Середній вік: {average_age:.1f}')
plt.title('Розподіл віку 100 осіб')
plt.xlabel('Вік')
plt.ylabel('Кількість людей')
plt.legend()


# Завдання 3
group_1 = [72, 75, 78, 80, 83, 85, 87, 90, 91, 88]
group_2 = [65, 68, 70, 73, 76, 78, 80, 82, 84, 79]
group_3 = [88, 85, 90, 92, 95, 87, 91, 89, 94, 93]

plt.figure(figsize=(9, 5))
plt.boxplot([group_1, group_2, group_3], tick_labels=['Група 1', 'Група 2', 'Група 3'])
plt.title('Порівняння результатів іспитів між групами')
plt.xlabel('Групи студентів')
plt.ylabel('Оцінки')
plt.grid(True, axis='y', linestyle='--', alpha=0.4)


# Завдання 4
days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Нд']
temperature = [18, 20, 19, 22, 24, 23, 21]
humidity = [65, 60, 68, 55, 50, 52, 58]

plt.figure(figsize=(10, 5))
plt.plot(days, temperature, marker='o', linewidth=2, color='tomato', label='Температура')
plt.plot(days, humidity, marker='s', linewidth=2, color='royalblue', label='Вологість')
plt.title('Температура та вологість за тиждень')
plt.xlabel('Дні')
plt.ylabel('Значення')
plt.legend()
plt.xticks(rotation=30)
plt.grid(True, linestyle='--', alpha=0.4)


# Завдання 5
hours = list(range(24))
server_load = [20, 18, 17, 16, 15, 18, 25, 35, 48, 55, 62, 68, 72, 75, 70, 66, 60, 58, 54, 50, 45, 38, 30, 24]

plt.figure(figsize=(10, 5))
plt.plot(hours, server_load, color='purple', linewidth=2)
plt.fill_between(hours, server_load, color='mediumpurple', alpha=0.3)
plt.title('Навантаження сервера протягом доби')
plt.xlabel('Години')
plt.ylabel('Навантаження (%)')
plt.grid(True, linestyle='--', alpha=0.4)


# Завдання 6
time_scale = ['Тиж 1', 'Тиж 2', 'Тиж 3', 'Тиж 4', 'Тиж 5', 'Тиж 6']
conversion = [2.1, 2.4, 2.6, 2.8, 3.0, 3.2]
retention = [58, 60, 61, 63, 64, 66]
average_check = [520, 540, 560, 590, 610, 630]
orders_count = [120, 135, 150, 165, 180, 195]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('Метрики продукту', fontsize=16)

axes[0, 0].plot(time_scale, conversion, marker='o', color='green')
axes[0, 0].set_title('Конверсія')
axes[0, 0].set_xlabel('Час')
axes[0, 0].set_ylabel('%')

axes[0, 1].plot(time_scale, retention, marker='o', color='blue')
axes[0, 1].set_title('Утримання')
axes[0, 1].set_xlabel('Час')
axes[0, 1].set_ylabel('%')

axes[1, 0].plot(time_scale, average_check, marker='o', color='orange')
axes[1, 0].set_title('Середній чек')
axes[1, 0].set_xlabel('Час')
axes[1, 0].set_ylabel('Грн')

axes[1, 1].plot(time_scale, orders_count, marker='o', color='red')
axes[1, 1].set_title('Кількість замовлень')
axes[1, 1].set_xlabel('Час')
axes[1, 1].set_ylabel('К-сть')

for ax in axes.flat:
    ax.grid(True, linestyle='--', alpha=0.4)

fig.tight_layout(rect=(0, 0, 1, 0.96))
plt.show()
