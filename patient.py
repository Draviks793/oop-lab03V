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
            raise ValueError(f"Возраст должен быть положительным! Получено: {value}")
        self._age = value
    
    @temperature.setter
    def temperature(self, value):
        """Инвариант: температура 35-42°C"""
        if value < 35 or value > 42:
            raise ValueError(f"Температура должна быть от 35 до 42! Получено: {value}")
        self.__temperature = value
    
    @height.setter
    def height(self, value):
        """Инвариант: рост > 0"""
        if value <= 0:
            raise ValueError(f"Рост должен быть положительным! Получено: {value}")
        self.__height = value
    
    @weight.setter
    def weight(self, value):
        """Инвариант: вес > 0"""
        if value <= 0:
            raise ValueError(f"Вес должен быть положительным! Получено: {value}")
        self.__weight = value
    
    @diagnosis.setter
    def diagnosis(self, value):
        """Установка диагноза."""
        self.__diagnosis = value
