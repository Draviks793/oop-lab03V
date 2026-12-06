class Patient:
    """Класс пациента больницы."""
    
    def __init__(self, name, age, temperature, height, weight, diagnosis="Не установлен"):
        self.name = name
        self._age = age
        self.__temperature = temperature
        self.__height = height
        self.__weight = weight
        self.__diagnosis = diagnosis
