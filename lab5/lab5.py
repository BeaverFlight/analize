import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import numpy as np

# Настройка стиля графиков
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# 1. Загрузка данных
df = pd.read_csv('weather1.csv', sep=';', encoding='utf-8', parse_dates=['Местное время в Перми'])

# Оставляем только нужные столбцы
columns_to_keep = [
    'Местное время в Перми', 'T', 'P', 'U', 'Ff', 'N', 'H', 'VV'
]
df = df[columns_to_keep]

# Преобразуем данные к числовым типам
numeric_columns = ['T', 'P', 'U', 'Ff', 'H', 'VV']
for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Обработка облачности - извлечем числовое значение
def extract_cloudiness(value):
    if pd.isna(value):
        return np.nan
    if '100%' in str(value):
        return 100
    # Ищем числа в строке
    import re
    numbers = re.findall(r'\d+', str(value))
    if numbers:
        return int(numbers[0])
    return np.nan

df['N_numeric'] = df['N'].apply(extract_cloudiness)

# Удалим строки с пропущенными значениями в ключевых столбцах
df_clean = df.dropna(subset=['T', 'U', 'P', 'Ff', 'N_numeric', 'H', 'VV'])

print(f"Загружено {len(df_clean)} записей")
print("\nПервые 5 строк данных:")
print(df_clean.head())


# 2. Точечная диаграмма температуры и влажности
plt.figure(figsize=(10, 6))
plt.scatter(df_clean['T'], df_clean['U'], alpha=0.6, s=30)
plt.xlabel('Температура (°C)')
plt.ylabel('Относительная влажность (%)')
plt.title('Точечная диаграмма: Температура vs Влажность')
plt.grid(True, alpha=0.3)
plt.show()

# 3. Точечная диаграмма с цветовым кодированием по облачности
plt.figure(figsize=(10, 6))

# Разделяем данные на две группы
cloud_100 = df_clean[df_clean['N_numeric'] == 100]
cloud_other = df_clean[df_clean['N_numeric'] != 100]

plt.scatter(cloud_100['T'], cloud_100['U'], alpha=0.7, s=30, 
           color='blue', label='Облачность 100%')
plt.scatter(cloud_other['T'], cloud_other['U'], alpha=0.7, s=30, 
           color='red', label='Облачность <100%')

plt.xlabel('Температура (°C)')
plt.ylabel('Относительная влажность (%)')
plt.title('Температура vs Влажность (цветом показана облачность)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()


# 3. Точечная диаграмма с цветовым кодированием по облачности
plt.figure(figsize=(10, 6))

# Разделяем данные на две группы
cloud_100 = df_clean[df_clean['N_numeric'] == 100]
cloud_other = df_clean[df_clean['N_numeric'] != 100]

plt.scatter(cloud_100['T'], cloud_100['U'], alpha=0.7, s=30, 
           color='blue', label='Облачность 100%')
plt.scatter(cloud_other['T'], cloud_other['U'], alpha=0.7, s=30, 
           color='red', label='Облачность <100%')

plt.xlabel('Температура (°C)')
plt.ylabel('Относительная влажность (%)')
plt.title('Температура vs Влажность (цветом показана облачность)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()


# 4. Линейная диаграмма изменения температуры
plt.figure(figsize=(12, 6))
plt.plot(df_clean['Местное время в Перми'], df_clean['T'], 
         linewidth=1, alpha=0.7)
plt.xlabel('Дата и время')
plt.ylabel('Температура (°C)')
plt.title('Изменение температуры с течением времени')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# 5. Среднемесячная температура - столбчатая диаграмма
# Добавляем столбец с месяцем
df_clean['Месяц'] = df_clean['Местное время в Перми'].dt.month

# Группируем по месяцам и считаем среднюю температуру
monthly_temp = df_clean.groupby('Месяц')['T'].mean()

# Названия месяцев на русском
month_names = ['Янв', 'Фев', 'Мар', 'Апр', 'Май', 'Июн', 
               'Июл', 'Авг', 'Сен', 'Окт', 'Ноя', 'Дек']

plt.figure(figsize=(10, 6))
plt.bar(monthly_temp.index, monthly_temp.values, 
        color='skyblue', edgecolor='navy', alpha=0.7)

plt.xlabel('Месяц')
plt.ylabel('Средняя температура (°C)')
plt.title('Среднемесячная температура в Перми')
plt.xticks(monthly_temp.index, [month_names[i-1] for i in monthly_temp.index])
plt.grid(True, alpha=0.3, axis='y')
plt.show()

print("Среднемесячные температуры:")
for month, temp in monthly_temp.items():
    print(f"{month_names[month-1]}: {temp:.1f}°C")


# 6. Ленточная диаграмма количества наблюдений по облачности
# Группируем данные по облачности
cloud_counts = df_clean['N'].value_counts().head(10)  # Топ-10 вариантов облачности

plt.figure(figsize=(10, 6))
plt.barh(cloud_counts.index, cloud_counts.values, 
         color='lightgreen', edgecolor='darkgreen')

plt.xlabel('Количество наблюдений')
plt.ylabel('Облачность')
plt.title('Количество наблюдений по типам облачности')
plt.tight_layout()
plt.show()



# 7. Гистограмма частот для температуры (10 диапазонов)
plt.figure(figsize=(10, 6))
plt.hist(df_clean['T'], bins=10, color='orange', 
         edgecolor='darkorange', alpha=0.7)
plt.xlabel('Температура (°C)')
plt.ylabel('Частота')
plt.title('Гистограмма распределения температуры (10 диапазонов)')
plt.grid(True, alpha=0.3)
plt.show()


# 8. Boxplot атмосферного давления по группам видимости
# Создаем группы по видимости
def get_visibility_group(vv):
    if vv < 5:
        return 'Менее 5 км'
    elif vv <= 15:
        return '5-15 км'
    else:
        return 'Более 15 км'

df_clean['Группа_видимости'] = df_clean['VV'].apply(get_visibility_group)

plt.figure(figsize=(10, 6))
sns.boxplot(data=df_clean, x='Группа_видимости', y='P')
plt.xlabel('Группа горизонтальной видимости')
plt.ylabel('Атмосферное давление (мм.рт.ст.)')
plt.title('Распределение атмосферного давления по группам видимости')
plt.grid(True, alpha=0.3)
plt.show()


# 9. Круговая диаграмма для высоты основания облаков
# Создаем группы по высоте облаков
def get_cloud_height_group(h):
    if h < 600:
        return 'Низкие (<600 м)'
    elif h < 1500:
        return 'Средние (600-1500 м)'
    elif h < 2500:
        return 'Высокие (1500-2500 м)'
    else:
        return 'Очень высокие (>2500 м)'

df_clean['Группа_облаков'] = df_clean['H'].apply(get_cloud_height_group)
cloud_height_counts = df_clean['Группа_облаков'].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(cloud_height_counts.values, labels=cloud_height_counts.index, 
        autopct='%1.1f%%', startangle=90, colors=sns.color_palette("pastel"))
plt.title('Распределение по высоте основания облаков')
plt.axis('equal')
plt.show()
