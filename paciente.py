from abc import ABC, abstractmethod # Importa las herramientas para crear clases abstractas

# Clase abstracta base para todos los tipos de pacientes
class Paciente(ABC):
    
    tasa_adm_clinica = 0.05  # Atributo de clase: representa una tasa administrativa del 5%
    
    def __init__(self,nombre,identificacion,costo_base_servicio,dias_hospitalizacion:int=0):
        
        # Atributos privados y protegidos del paciente
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__costo_base_servicio = float(costo_base_servicio) 
        self._dias_hospitalizacion = int(dias_hospitalizacion)
       
        
    # Métodos getters para acceder a los atributos privados
    def get_nombre(self):
        return self.__nombre
    
    def get_identificacion(self):
        return self.__identificacion
    
    def get_costo_base_servicio(self):
        return self.__costo_base_servicio
    
    def get_diashp(self):
        return self._dias_hospitalizacion
    
    # Método abstracto que obliga a las subclases a implementar su propio cálculo de costo
    @abstractmethod
    def calcular_costo_final(self):
        pass
    
    # Muestra información general del paciente
    def mostrar_datos(self) -> str:
        return f"paciente:{self.__nombre}\n {self.__identificacion}"