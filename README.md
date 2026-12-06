# Лабораторная работа №3 — Git и ООП

## Описание
Проект демонстрирует работу с Git и инкапсуляцию на примере класса Patient.

## Класс Patient
Моделирует пациента больницы для расчёта ИМТ и времени восстановления.

### Атрибуты
- name (public) — имя пациента
- _age (protected) — возраст
- __temperature (private) — температура тела (°C)
- __height (private) — рост (см)
- __weight (private) — вес (кг)
- __diagnosis (private) — диагноз

### Инварианты
- age > 0
- temperature: 35–42°C
- height > 0
- weight > 0

### Методы
- calculate_bmi() — расчёт индекса массы тела
- get_bmi_category() — категория ИМТ
- calculate_recovery_time() — расчёт времени восстановления (дни)
- display_info() — вывод полной информации о пациенте

## Формулы
- ИМТ = вес / (рост в метрах)^2
- Время восстановления = базовое время (7 дней) × коэффициент температуры × коэффициент ИМТ

## Запуск
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python patient.py

## Автор
Денис Войко