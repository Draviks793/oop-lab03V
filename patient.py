class Patient:
    """Класс пациента больницы."""
    
    def __init__(self, name, age, temperature, height, weight, diagnosis="Не установлен"):
        self.name = name
        self._age = 0
        self.__temperature = 0.0
        self.__height = 0.0
        self.__weight = 0.0
        self.__diagnosis = diagnosis
        
        # Валидация через сеттеры (инварианты)
        self.age = age
        self.temperature = temperature
        self.height = height
        self.weight = weight
    
    # === ГЕТТЕРЫ ===
    @property
    def age(self):
        """Возвращает возраст пациента."""
        return self._age
    
    @property
    def temperature(self):
        """Возвращает температуру пациента."""
        return self.__temperature
    
    @property
    def height(self):
        """Возвращает рост пациента (в см)."""
        return self.__height
    
    @property
    def weight(self):
        """Возвращает вес пациента (в кг)."""
        return self.__weight
    
    @property
    def diagnosis(self):
        """Возвращает диагноз пациента."""
        return self.__diagnosis
    
    # === СЕТТЕРЫ С ИНВАРИАНТАМИ ===
    @age.setter
    def age(self, value):
        """Инвариант: возраст > 0"""
        if value <= 0:
            raise ValueError(f"Возраст должен быть положительным, получено: {value}")
        self._age = value
    
    @temperature.setter
    def temperature(self, value):
        """Инвариант: температура 35-42°C"""
        if value < 35 or value > 42:
            raise ValueError(f"Температура должна быть от 35 до 42, получено: {value}")
        self.__temperature = value
    
    @height.setter
    def height(self, value):
        """Инвариант: рост > 0"""
        if value <= 0:
            raise ValueError(f"Рост должен быть положительным, получено: {value}")
        self.__height = value
    
    @weight.setter
    def weight(self, value):
        """Инвариант: вес > 0"""
        if value <= 0:
            raise ValueError(f"Вес должен быть положительным, получено: {value}")
        self.__weight = value
    
    @diagnosis.setter
    def diagnosis(self, value):
        """Установка диагноза."""
        self.__diagnosis = value
    
    # === ВЫЧИСЛИТЕЛЬНЫЕ МЕТОДЫ ===
    def calculate_bmi(self):
        """Расчёт индекса массы тела (ИМТ).
        Формула: вес / (рост в метрах)^2
        """
        height_m = self.__height / 100
        return self.__weight / (height_m ** 2)
    
    def get_bmi_category(self):
        """Определение категории ИМТ."""
        bmi = self.calculate_bmi()
        if bmi < 18.5:
            return "Недостаточный вес"
        elif bmi < 25:
            return "Норма"
        elif bmi < 30:
            return "Избыточный вес"
        else:
            return "Ожирение"
    
    def calculate_recovery_time(self):
        """Расчёт времени восстановления (в днях).
        Формула: базовое время * коэффициент температуры * коэффициент ИМТ
        Базовое время = 7 дней
        Коэффициент температуры: 36.6 = 1.0, отклонение +/- 1°C = +/- 0.2
        Коэффициент ИМТ: норма = 1.0, отклонение = +0.3 за каждую категорию
        """
        base_days = 7
        
        # Коэффициент температуры
        temp_diff = abs(self.__temperature - 36.6)
        temp_coeff = 1.0 + (temp_diff * 0.2)
        
        # Коэффициент ИМТ
        bmi = self.calculate_bmi()
        if 18.5 <= bmi < 25:
            bmi_coeff = 1.0
        elif bmi < 18.5 or bmi < 30:
            bmi_coeff = 1.3
        else:
            bmi_coeff = 1.6
        
        return base_days * temp_coeff * bmi_coeff
    
    def display_info(self):
        """Вывод полной информации о пациенте."""
        print(f"\n{'='*50}")
        print(f"Пациент: {self.name}")
        print(f"  Возраст: {self._age} лет")
        print(f"  Температура: {self.__temperature}°C")
        print(f"  Рост: {self.__height} см")
        print(f"  Вес: {self.__weight} кг")
        print(f"  Диагноз: {self.__diagnosis}")
        print(f"  {'─'*46}")
        print(f"  ИМТ: {self.calculate_bmi():.1f} ({self.get_bmi_category()})")
        print(f"  Время восстановления: {self.calculate_recovery_time():.1f} дней")


if __name__ == "__main__":
    # Создание пациентов
    patient1 = Patient("Иванов Иван", 35, 36.6, 175, 70, "ОРВИ")
    patient2 = Patient("Петрова Мария", 28, 38.5, 165, 55, "Грипп")
    patient3 = Patient("Сидоров Пётр", 45, 37.2, 180, 95, "Гипертония")
    
    # Вывод информации
    print("=== ИНФОРМАЦИЯ О ПАЦИЕНТАХ ===")
    patient1.display_info()
    patient2.display_info()
    patient3.display_info()
    
    # Проверка валидации
    print("\n=== ПРОВЕРКА ИНВАРИАНТОВ ===")
    try:
        bad_patient = Patient("Тест", -5, 36.6, 170, 70)
    except ValueError as e:
        print(f"Ошибка: {e}")
    
    try:
        patient1.temperature = 45
    except ValueError as e:
        print(f"Ошибка: {e}")
    
    try:
        patient1.weight = -10
    except ValueError as e:
        print(f"Ошибка: {e}")
