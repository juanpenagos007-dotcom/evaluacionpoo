from paciente import Paciente

# Clase que administra el sistema de la clínica
class SistemaClinica:
    def __init__(self):
        self.lista_pacientes = [] # Lista para guardar todos los pacientes
        
     # Agrega pacientes al sistema    
    def agregar_paciente(self, paciente):
        if not isinstance(paciente, Paciente):
            raise TypeError("El objeto debe ser una instancia de Paciente o sus subclases.")
        self.lista_pacientes.append(paciente)
        
     # Genera un reporte de los costos totales    
    def generar_reporte_costos(self):
        print("\n==== REPORTE DE COSTOS CLÍNICA =====\n") 
        total_facturacion = 0
        total_tasa_admin = 0
        
        for p in self.lista_pacientes:
            p.mostrar_datos()
            costo_final = p.calcular_costo_final()
            
            # calcular subtotal según tipo de paciente
            if type(p).__name__ == "PacienteGeneral":
                subtotal = p.get_costo_base_servicio() * 0.9  # descuento 10%
            elif type(p).__name__ == "PacienteUrgencias":
                subtotal = p.get_costo_base_servicio() + p.recargo_urgencias
            elif type(p).__name__ == "PacienteUCI":
                subtotal = p.get_costo_base_servicio() + p._dias_hospitalizacion * p.costo_dia_uci
            else:
                subtotal = p.get_costo_base_servicio()  # fallback
                
            tasa_admin = costo_final - subtotal
            total_tasa_admin += tasa_admin
            total_facturacion += costo_final
            
            print(f"Costo final: ${costo_final:,.2f}")
            print("-" * 50)
        
        print(f"\nTotal Facturación: ${total_facturacion:,.2f}")
        print(f"Total Ingresos por Tasa Administrativa: ${total_tasa_admin:,.2f}")
        print("======= FIN DEL REPORTE ======")
