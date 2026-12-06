class Patient:
    """Класс пациента больницы."""
    
    def __init__(self, name, age, temperature, height, weight, diagnosis="Не установлен"):
        self.name = name
        self._age = 0
        self.__temperature = 0.0
        self.__height = 0.0
        self.__weight = 0.0
        self.__diagnosis = diagnosis
        
        self.age = age
        self.temperature = temperature
        self.height = height
        self.weight = weight
    
    @property
    def age(self):
        return self._age
    
    @property
    def temperature(self):
        return self.__temperature
    
    @property
    def height(self):
        return self.__height
    
    @property
    def weight(self):
        return self.__weight
    
    @property
    def diagnosis(self):
        return self.__diagnosis
    
    @age.setter
    def age(self, value):
        if value <= 0:
            raise ValueError(f"Возраст должен быть положительным, получено: {value}")
        self._age = value
    
    @temperature.setter
    def temperature(self, value):
        if value < 35 or value > 42:
            raise ValueError(f"Температура должна быть от 35 до 42, получено: {value}")
        self.__temperature = value
    
    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError(f"Рост должен быть положительным, получено: {value}")
        self.__height = value
    
    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError(f"Вес должен быть положительным, получено: {value}")
        self.__weight = value
    
    @diagnosis.setter
    def diagnosis(self, value):
        self.__diagnosis = value
    
    def calculate_bmi(self):
        height_m = self.__height / 100
        return self.__weight / (height_m ** 2)
    
    def get_bmi_category(self):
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
        base_days = 7
        temp_diff = abs(self.__temperature - 36.6)
        temp_coeff = 1.0 + (temp_diff * 0.2)
        bmi = self.calculate_bmi()
        if 18.5 <= bmi < 25:
            bmi_coeff = 1.0
        elif bmi < 18.5 or bmi < 30:
            bmi_coeff = 1.3
        else:
            bmi_coeff = 1.6
        return base_days * temp_coeff * bmi_coeff
    
    def get_health_status(self):
        """Оценка состояния здоровья на основе температуры и ИМТ."""
        bmi = self.calculate_bmi()
        temp = self.__temperature
        
        if temp < 36.0:
            temp_status = "пониженная"
        elif temp <= 37.0:
            temp_status = "нормальная"
        elif temp <= 38.0:
            temp_status = "повышенная"
        else:
            temp_status = "высокая"
        
        if bmi < 18.5:
            bmi_status = "недостаточный"
        elif bmi < 25:
            bmi_status = "нормальный"
        elif bmi < 30:
            bmi_status = "избыточный"
        else:
            bmi_status = "ожирение"
        
        return f"Температура {temp_status} ({temp}°C), ИМТ {bmi_status} ({bmi:.1f})"
    
    def display_info(self):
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
        print(f"  Состояние: {self.get_health_status()}")


if __name__ == "__main__":
    patient1 = Patient("Иванов Иван", 35, 36.6, 175, 70, "ОРВИ")
    patient2 = Patient("Петрова Мария", 28, 38.5, 165, 55, "Грипп")
    patient3 = Patient("Сидоров Пётр", 45, 37.2, 180, 95, "Гипертония")
    
    print("=== ИНФОРМАЦИЯ О ПАЦИЕНТАХ ===")
    patient1.display_info()
    patient2.display_info()
    patient3.display_info()
    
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


def broken_method():
 
pass

