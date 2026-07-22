"""
La clase EstadisticasAnual se utilizará para mantener información sobre
estadísticas de Situaciones de Violencia en Argentina en un año en particular
"""
import matplotlib.pyplot as plt
class EstadisticasAnual:
  def __init__(self, anio: int, cant_llamadas_por_provincia:dict[str,int], promedio_edad_llamantes: int):
    self.anio = anio
    self.cant_llamadas_por_provincia = cant_llamadas_por_provincia
    self.promedio_edad_llamantes = promedio_edad_llamantes

  def __str__(self) -> str:
    return f"Año: {self.anio}, Promedio Edad: {self.promedio_edad_llamantes}"

  def getAnio(self) -> int:
    return self.anio

  def getCantLlamadasPorProvincia(self) -> dict[str,int]:
    return self.cant_llamadas_por_provincia

  def getPromedioEdadLlamantes(self) -> int:
    return self.promedio_edad_llamantes
  
  def graficarLLamadasPorProvincia(self) -> None:
    plt.figure(figsize = (14,6)) 
    plt.ylim(0, max(self.getCantLlamadasPorProvincia().values()) * 1.2)
    plt.xticks(rotation = 90, fontsize=8); 
    plt.xlabel('Provincia',fontsize=10) 
    plt.ylabel('Cantidad de llamadas',fontsize=10) 
    plt.title(f'Estadistica anual {self.anio}',fontsize=15) 
    plt.bar(self.getCantLlamadasPorProvincia().keys(), self.getCantLlamadasPorProvincia().values())
    plt.tight_layout()
    plt.show()
    pass

