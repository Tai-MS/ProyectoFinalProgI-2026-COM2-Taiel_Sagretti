"""
La clase EstadisticasViolencia se utilizará para mantener información sobre
estadísticas de Situaciones de Violencia en Argentina, para todos los años
que se disponga de datos
"""
from EstadisticasAnual import EstadisticasAnual
import matplotlib.pyplot as plt

class EstadisticasViolencia:
  def __init__(self, estadisticasAnuales: list[EstadisticasAnual]):
    self.estadisticasAnuales = estadisticasAnuales
    pass

#Texto
  def compararPromediosEdadesPorAnio(self):
    for estadistica in self.estadisticasAnuales:
      print(f"Año: {estadistica.getAnio()}, edad promedio: {estadistica.getPromedioEdadLlamantes()}")
    pass

#Texto
  def minimaEdadPromedioyAnio(self):
    minima_edad = self.estadisticasAnuales[0].getPromedioEdadLlamantes()
    anio_minimo = self.estadisticasAnuales[0].getAnio()

    for estadistica in self.estadisticasAnuales:
        if estadistica.getPromedioEdadLlamantes() < minima_edad:
            minima_edad = estadistica.getPromedioEdadLlamantes()
            anio_minimo = estadistica.getAnio()
            
    return f"El año con menor promedio de edad es {anio_minimo} con {minima_edad} años"

    
#Grafico
  def compararGraficamenteDosAnios(self,anio1, anio2):
    datos_anio1 = None
    datos_anio2 = None
    for estadistica in self.estadisticasAnuales:
        if estadistica.getAnio() == anio1:
            datos_anio1 = estadistica

        if estadistica.getAnio() == anio2:
            datos_anio2 = estadistica


    if datos_anio1 is None or datos_anio2 is None:
        print("No se encontró alguno de los años")
        return

    total1 = sum(datos_anio1.getCantLlamadasPorProvincia().values())
    total2 = sum(datos_anio2.getCantLlamadasPorProvincia().values())


    plt.figure(figsize=(5, 4))
    plt.bar([str(anio1), str(anio2)], [total1, total2], color=['steelblue', 'coral'])
    plt.xlabel('Año')
    plt.ylabel('Cantidad de llamadas')
    plt.title(f'Comparación de llamadas totales: {anio1} vs {anio2}')
    plt.tight_layout()
    plt.show()
    pass

  def __str__(self):
    resultado = ""
    for i in self.estadisticasAnuales:
        resultado += str(i) + "\n"
    return resultado
