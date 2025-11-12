from paciente import Paciente

# Clase que representa a un paciente general (consulta o control)
class PacienteGeneral(Paciente):
    def __init__(self, nombre,identificacion, costo_base_servicio,tipo_consulta,descuento_eps):
        super().__init__(nombre, identificacion, costo_base_servicio) # Se llama al constructor de la clase padre (Paciente)
        self.__tipo_consulta = tipo_consulta
        self.__descuento_eps = float(descuento_eps)
        
    # Calcula el costo total aplicando descuento y tasa administrativa
    def calcular_costo_final(self) -> float:
        costo = self.get_costo_base_servicio()
        descuento = costo * self.__descuento_eps
        subtotal = costo - descuento
        tasa_admin = subtotal * Paciente.tasa_adm_clinica
        return subtotal + tasa_admin
    
    # Muestra los datos específicos del paciente general
    def mostrar_datos(self):
        print(super().mostrar_datos())
        print(f"Tipo de consulta: {self.__tipo_consulta}")
        print(f"Descuento EPS: {self.__descuento_eps * 100:.0f}%")