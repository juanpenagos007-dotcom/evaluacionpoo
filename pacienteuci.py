from paciente import Paciente

# Clase que representa a un paciente internado en UCI
class PacienteUCI(Paciente):
    costo_dia_uci = 80000 # Costo fijo por día en UCI
    
    def __init__(self, nombre,identificacion,costo_base_servicio,dias_hospitalizacion,soporte_vital):
        
        super().__init__(nombre, identificacion, costo_base_servicio,dias_hospitalizacion)
        self.__soporte_vital = bool(soporte_vital)
    # Calcula el costo final sumando el valor por días en UCI y la tasa administrativa    
    def calcular_costo_final(self) -> float:
       costo_tratamiento = self.get_costo_base_servicio() + (self._dias_hospitalizacion * PacienteUCI.costo_dia_uci)
       tasa_admin = costo_tratamiento * Paciente.tasa_adm_clinica
       return costo_tratamiento + tasa_admin
   
    # Muestra los datos del paciente UCI
    def mostrar_datos(self):
        print(super().mostrar_datos())
        print(f"Dias hospitalizacion: {self._dias_hospitalizacion}")
        print(f"Soporte vital avanzado: {'Si' if self.__soporte_vital else 'No'}")
        print(f"Costo por dia UCI: ${PacienteUCI.costo_dia_uci:,.2f}")