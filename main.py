import csv
from EstadisticasAnual import EstadisticasAnual
from EstadisticasViolencia import EstadisticasViolencia

def fusionarArchivosCSV(lista_archivos_entrada: list[str], archivo_salida: str) -> None:
    """
    Fusiona varios CSV en uno solo, conservando una única cabecera
    y descartando registros con fecha o
    prov_residencia_persona_en_situacion_violencia nulos.
    """
    primera_vez = True

    #Crea el archivo con el nombre proporcionado y lo tiene en modo escritura
    with open(f"{archivo_salida}.csv", "w", encoding="utf-8-sig", newline="") as salida:

        escritor = None

        #Recorre los archivos pasados en el array y abre cada uno de ellos
        #en modo lectura
        for archivo_entrada in lista_archivos_entrada:

            with open(archivo_entrada, "r", encoding="utf-8-sig") as entrada:

                lector = csv.DictReader(entrada)

                # Normaliza los nombres de columnas de la cabecera a minúsculas 
                lector.fieldnames = [
                    campo.strip().lower()
                    for campo in lector.fieldnames
                    if campo is not None
                ]

                #Válida si es la primera vez que se escribe en el nuevo archivo.
                #Si es la primera vez, copia la cabecera. De lo contrario se la salta
                if primera_vez:

                    escritor = csv.DictWriter(
                        salida,
                        fieldnames=lector.fieldnames
                    )

                    escritor.writeheader()
                    primera_vez = False

                #Se encarga de recorrer y copiar cada fila de los archivos originales en 
                #el nuevo archivo, si alguno de los registros tiene la fecha o prov_residencia_persona_en_situacion_violencia
                #como nulos, descarta el registro
                for fila in lector:

                    fecha = fila.get("fecha", "").strip()

                    provincia = fila.get(
                        "prov_residencia_persona_en_situacion_violencia",
                        ""
                    ).strip()

                    if fecha == "" or provincia == "":
                        continue
                    fila.pop(None, None)
                    fila.pop("", None)        
                    escritor.writerow(fila)
# help(fusionarArchivosCSV)
#invocar la función
fusionarArchivosCSV(["datosVG2020.csv","datosVG2021.csv", "datosVG2022.csv"], "datos_filtrados")

def obtenerAnios(nombre_archivo: str) -> list[int]:
  """
  obtenerAnios es una funcion que recibe recibe el nombre de un archivo (con el formato
  publicado de la linea 144) y devuelve la lista de años que aparecen en el archivo
  """
  listado_anios = [];
  with open(nombre_archivo, "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        fecha = fila.get("fecha")
        anio = int(fecha.split("-")[0])
        if anio not in listado_anios:
            listado_anios.append(anio)  
       
    print(listado_anios)
  return listado_anios

# help(obtenerAnios)
obtenerAnios("datos_filtrados.csv")

def crearEstadisticasAnualDesdeArchivo(nombre_archivo: str, anio:int) -> tuple[dict[str,int],int] | None:
  """
  crearEstadisticasAnualDesdeArchivo recibe el nombre de un archivo (con el formato publicado de la linea 144)
  y un año y devuelve:
    - None si no hay datos de dicho año en el archivo
    - un diccionario contar_provincias: dict[str,int]
        donde las claves son las provincias argentinas desde donde se realizaron llamadas ese año
        a la linea 144 y los valores son la cantidad de llamadas que recibió cada provincia en dicho año,
      y promedio_edades: int
        que es el promedio de edades de las personas que llamaron a esa línea durante todo el año
  """
  contar_provincias = {}
  suma_edades = 0
  cant_denuncias = 0
  promedio_edad = 0
  with open(nombre_archivo, "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)
    #Recorre cada fila del archivo 
    for fila in lector:
        #Aunque el año ya se encuentra en el titulo del archivo, por seguridad se verifica que la denuncia
        #corresponda al año solicitado
        fecha = fila.get("fecha") or fila.get("Fecha")
        anio_denuncia = int(fecha.split("-")[0])
        if anio == anio_denuncia:
            clave_prov = fila.get("prov_residencia_persona_en_situacion_violencia")
            edad_denunciante = fila.get("edad_persona_en_situacion_de_violencia")
            #Si la persona denunciate dió su edad se suma 1 al contador y su edad para luego poder hacer
            #el promedio de la edad del denunciante
            if edad_denunciante:
                suma_edades += int(edad_denunciante)
                cant_denuncias += 1
            if clave_prov in contar_provincias:
                contar_provincias[clave_prov] += 1
            else:
                contar_provincias[clave_prov] = 1
  if len(contar_provincias) > 0:                  
    promedio_edad = int(suma_edades / cant_denuncias)
    return (contar_provincias, promedio_edad)  
  pass

# help(crearEstadisticasAnualDesdeArchivo)
print(crearEstadisticasAnualDesdeArchivo("datosVG2022.csv", 2022))


def crearObjetosEstadisticasAnual(archivo: str) -> list[EstadisticasAnual]:
   anios = obtenerAnios(archivo)
   lista = []
   for i in anios:
    resultado = crearEstadisticasAnualDesdeArchivo(archivo, i)
    if resultado is not None:
        estadistica_anual = EstadisticasAnual(i, resultado[0], resultado[1])
        lista.append(estadistica_anual)
   return lista


# Llamar al método para crear los graficos por cada año 
lista_estadisticas = crearObjetosEstadisticasAnual("datos_filtrados.csv")

for estadistica in lista_estadisticas:
    estadistica.graficarLLamadasPorProvincia()

#Instancia de EstadisticasViolencia
estadisticasViolencia = EstadisticasViolencia(lista_estadisticas)
#Llamadas a metodos de la instancia anterior
estadisticasViolencia.compararGraficamenteDosAnios(2020,2021)
estadisticasViolencia.minimaEdadPromedioyAnio()
estadisticasViolencia.compararPromediosEdadesPorAnio()