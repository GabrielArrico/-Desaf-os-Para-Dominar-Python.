#🔧 Desafío: Gestión de Recursos de Taller

trabajos_pendientes = ["Motor_Check", "Frenos_Rep", "Neumatico_Swap", "Electronica_Fix"]

habilidades_tecnicos = {
    "Ana": {"Mecanica", "Diagnostico", "Neumaticos"},
    "Beto": {"Electronica", "Mecanica", "Soldadura"},
    "Carla": {"Neumaticos", "Diagnostico", "Frenos"},
    "Dani": {"Electronica", "Diagnostico", "Mecanica"}
}

requisitos_trabajo = {
    "Motor_Check": ("Diagnostico", 8, {"Llave_Torque", "Scanner"}), # (Habilidad, Prioridad, Conjunto de Herramientas)
    "Frenos_Rep": ("Frenos", 6, {"Llave_Rueda", "Calibrador"}),
    "Neumatico_Swap": ("Neumaticos", 3, {"Gato_Hid", "Llave_Rueda"}),
    "Electronica_Fix": ("Electronica", 9, {"Osciloscopio", "Soldador"})
}

piezas_stock = {"Llave_Torque", "Scanner", "Gato_Hid", "Llave_Rueda", "Calibrador", "Osciloscopio"} # Piezas en inventario
prioridad_maxima_asignable = 7 # Máxima prioridad que un técnico puede tomar en un día normal.


#Define la Función verificar_herramientas(trabajo):
#Toma el nombre de un trabajo como argumento.
#Debe comparar el conjunto de herramientas requerido para ese trabajo (dentro de requisitos_trabajo) con el conjunto de piezas_stock.
#Retorna True si TODAS las herramientas requeridas están en piezas_stock (usa una operación de conjuntos).
#Retorna False en caso contrario

def verificar_herramientas(trabajo):
    
    datos_trabajo = requisitos_trabajo[trabajo]
    herramientas_necesarias = datos_trabajo[2]

    print(f"\n[!] Trabajo: {trabajo}")
    print(f"\t[+] Herramientas Necesarias: {herramientas_necesarias}")

    if herramientas_necesarias.issubset(piezas_stock):
        return True
    else:
        return False

#Define la Función evaluar_tecnico(nombre_trabajo, habilidad_necesaria, prioridad):
#Toma el nombre del trabajo, la habilidad y la prioridad como argumentos.
#Itera sobre el diccionario habilidades_tecnicos (.items()).
#Para cada técnico, verifica dos condiciones (usando el operador and): 
# a. Si la habilidad_necesaria se encuentra en su conjunto de habilidades. 
# b. Si la prioridad del trabajo es menor o igual a prioridad_maxima_asignable.
#Si ambas se cumplen: Imprime [APTO] [Técnico] es apto para [Trabajo] (Prioridad: [N]).
#Si la habilidad se cumple pero la prioridad es muy alta: Imprime [PRIORIDAD ALTA] [Técnico] tiene la habilidad, pero la prioridad ([N]) excede el límite..
#Si NO cumple la habilidad: Imprime un mensaje que indica que el técnico no tiene la habilidad.

def evaluar_tecnico (trabajo, habilidad_necesaria, prioridad):
    
    datos_trabajo = requisitos_trabajo[trabajo]
    habilidad_necesaria = datos_trabajo[0]
    prioridad = datos_trabajo[1]
    
    for tecnico, habiliades in habilidades_tecnicos.items():
        if habilidad_necesaria in habiliades and prioridad <= prioridad_maxima_asignable:
            print("\t\t[APTO/A] Tecnico/a: {} Es apto para {} (Prioridad {})".format(tecnico,trabajo,prioridad))
        else: 
            print(f"\t\t[NO APTO/A] {tecnico}")



#Bucle Principal y Filtros:
#Itera sobre el diccionario requisitos_trabajo.
#Dentro de la iteración, desempaca el valor (la tupla de requisitos) y la clave (nombre del trabajo).
#Primero, usa la función verificar_herramientas() para chequear si las piezas están en stock.
#Si el stock es insuficiente: Imprime [BLOQUEADO] El trabajo [Trabajo] no se puede iniciar por falta de herramientas. y usa continue para saltar el resto del ciclo.
#Si el stock es suficiente: Llama a la función evaluar_tecnico() con los datos de ese trabajo.
    
for trabajo, requisitos in requisitos_trabajo.items():
    
    if not  verificar_herramientas(trabajo):
        print(f"[BLOQUEANDO] El trabajo {trabajo} no se puede inicar por falta de herramientas\n")
        continue
    else:
         
        datos_trabajo = requisitos_trabajo[trabajo]
        prioridad = datos_trabajo[1]
        habilidad_necesaria = datos_trabajo[0]
    
        evaluar_tecnico(trabajo,habilidad_necesaria,prioridad)

