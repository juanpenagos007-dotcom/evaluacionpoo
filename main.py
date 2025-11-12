from pacienteg import PacienteGeneral
from pacienteurgencia import PacienteUrgencias
from pacienteuci import PacienteUCI
from sistemaclinica import SistemaClinica

# Punto de entrada del programa
def main():
    sistema = SistemaClinica() # Se crea el sistema de la clínica
    
    # Se crean tres pacientes de distintos tipos
    
    p1 = PacienteGeneral("Ana Pérez","123",150000,"Control",0.10)
    p2 = PacienteUrgencias("Luis Gómez","456",200000,3)
    p3 =PacienteUCI("María López","789",150000,2,True)
    
    # Se agregan los pacientes al sistema
    sistema.agregar_paciente(p1)
    sistema.agregar_paciente(p2)
    sistema.agregar_paciente(p3)
    
    # Se genera el reporte final
    sistema.generar_reporte_costos()
    
# Ejecuta el programa solo si este archivo se ejecuta directamente    
if __name__ == "__main__":
    main()