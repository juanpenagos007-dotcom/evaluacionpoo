from paciente import Paciente
 
# Clase que representa a un paciente de urgencias
class PacienteUrgencias(Paciente):
    recargo_urgencias = 50000  # Valor fijo adicional por atención de urgencia
    
    def __init__(self, nombre, identificacion, costo_base_servicio, prioridad):
        # Se llama al constructor del padre
        super().__init__(nombre, identificacion, costo_base_servicio)
        self.__prioridad = int(prioridad)
     
    # Calcula el costo total sumando el recargo de urgencias y la tasa administrativa    
    def calcular_costo_final(self) -> float:
       subtotal = self.get_costo_base_servicio() + PacienteUrgencias.recargo_urgencias
       tasa_admin = subtotal * Paciente.tasa_adm_clinica
       return subtotal + tasa_admin
   
    # Muestra los datos del paciente de urgencias 
    def mostrar_datos(self):
        print(super().mostrar_datos())
        print(f"Nivel de prioridad: {self.__prioridad}")
        print(f"Recargo por urgencias: {PacienteUrgencias.recargo_urgencias:,.2f}")