#Ejercicio 1— “Caja del Kiosco”

#Solicitamos al usuario que ingrese su nombre:
nombre_cliente = input("Ingrese nombre del cliente: ")
#Se verifica que se haya ingresado un nombre válido (solo caracteres alfabéticos)
while nombre_cliente.isalpha() == False or nombre_cliente == "":
    print("El nombre ingresado es incorrecto \n (Se deben ingresar solo caracteres alfabéticos)\n\n")
    nombre_cliente = input("Ingrese nombre del cliente: ")
#Limpio la pantalla e imprimo el nombre del cliente
    print("\033[H\033[2J", end="")
    print(f"\033[FCliente: {nombre_cliente}")
#Solicitamos al usuario que ingrese la cantidad de productos a comprar:
print("Ingrese la cantidad de productos a comprar: ", end="")
cant_prod = input()
#Limpio la pantalla e imprimo el nombre del cliente y cantidad de productos a comprar
print("\033[H\033[2J", end="")
print(f"\033[FCliente: {nombre_cliente}")
print(f"Cantidad de productos: {cant_prod}")
while cant_prod.isdigit() == False or int(cant_prod) <= 0:
    print("Se debe ingresar valores numéricos ! ! !\n\n\n")
    print("Ingrese la cantidad de productos a comprar: ", end="")
    cant_prod = input()
    
    if cant_prod < 0:
        print("El valor debe ser un número entero positivo ! ! !\n\n\n")
    else:
        #Limpio la pantalla e imprimo el nombre del cliente y cantidad de productos a comprar
        print("\033[H\033[2J", end="")
        print(f"\033[FCliente: {nombre_cliente}")
        print(f"Cantidad de productos: {cant_prod}")

#inicializo las variables para el cálculo del total con y sin descuento
cantidad_prod_verif = int(cant_prod)
total_con_descuento = 0.0   
total_sin_descuento = 0.0
for x in range(1,cantidad_prod_verif + 1):
    print(f"Ingrese el valor del producto {x}: ", end="")
    precio_producto = input()
    while precio_producto.isdigit() == False or float(precio_producto) <= 0:
        print("El valor debe ser un número válido !!!\n\n")
        print(f"Ingrese el valor del producto {x}: ", end="")
        precio_producto = input()

    precio_prod_verif = float(precio_producto)
    total_sin_descuento += precio_prod_verif
#Solicitamos al usuario que indique si tiene descuento o no
    print(f"\033[FProducto {x}: $ {precio_producto} // Descuento  (S/N): ", end="")
    hay_descu = input()
    while hay_descu != "S" and hay_descu != "s" and hay_descu != "N" and hay_descu != "n":
        print("Ingresó un dato incorrecto ! ! !\n\n\n")
        print(f"\033[FProducto {x}: $ {precio_producto} // Descuento  (S/N): ")
        hay_descu = input()
    if hay_descu == "S" or hay_descu == "s":
        precio_final = precio_prod_verif - (precio_prod_verif * 0.1)
    else:
        precio_final = precio_prod_verif

    total_con_descuento += precio_final


#Suma de totales y cálculo de ahorro y promedio
ahorro_total = total_sin_descuento - total_con_descuento
promedio_producto = total_con_descuento / cantidad_prod_verif

#Imprimimos los resultados finales
print(f"\n\nTotal sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio_producto:.2f}")



#Ejercicio 2 — “Acceso al Campus y Menú Seguro”


#Declaracion y definicion de variables para login
usuario_correcto = "alumno"
clave_correcta = "python123"

#Declaracion de variables para login
intentos_maximos = 3
intento_actual = 1
acceso_concedido = False

print("--- SISTEMA DE CONTROL DE ACCESO ---")

#Login (3 intentos máximos)
while intento_actual <= intentos_maximos:
    print(f"\nIntento {intento_actual}/{intentos_maximos}")
    usuario_ingresado = input("Usuario: ")
    clave_ingresada = input("Clave: ")
    
    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        print("Acceso concedido.")
        acceso_concedido = True
        break  # Rompe el bucle de login al ingresar correctamente
    else:
        print("Error: credenciales inválidas.")
        intento_actual += 1

#BLoqueo de cuenta y salida del programa
if not acceso_concedido:
    print("\nCuenta bloqueada")
    

#Menú de opciones
while acceso_concedido:
    print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
    opcion_ingreso = input("Opción: ")
    
    #Validación del menú
    if not opcion_ingreso.isdigit():
        print("Error: ingrese un número válido.")
        continue
        
    opcion = int(opcion_ingreso)
    
    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.")
        continue  # Vuelve al inicio del menú

    #Ingreso a opciones del menú
    #Muestro el estado de inscripción
    if opcion == 1:
        print("Inscripto")
        
    elif opcion == 2:
        #Ingreso al cambio de clave
        while True:
            nueva_clave = input("Ingrese la nueva clave (mínimo 6 caracteres): ")
            
            # Validación de longitud
            if len(nueva_clave) < 6:
                print("Error: La clave debe tener mínimo 6 caracteres. Rechazada.")
                continue
                
            confirmacion = input("Confirme su nueva clave: ")
            
            # Validación de ingreso de la nueva clave y su confirmación
            if nueva_clave == confirmacion:
                clave_correcta = nueva_clave  # Se actualiza la clave en memoria
                print("Clave cambiada con éxito.")
                break 
            else:
                print("Error: Las claves no coinciden. Intente de nuevo.")
    #Ingreso a mensaje motivacional            
    elif opcion == 3:
        print("Mensaje motivacional: 'El quinto pomodoro es el vencido ! ! !'")
        
    elif opcion == 4:
        print("Sesión cerrada.")
        break
        



#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

#Inicializacion de variables
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

#Solicito y valido nombre del operador
nombre_operador = input("Ingrese el nombre del operador: ")
while not nombre_operador.isalpha() or nombre_operador == "":
    print("Error: El nombre debe contener solo letras.")
    nombre_operador = input("Ingrese el nombre del operador: ")

print(f"\n¡Bienvenido/a {nombre_operador} al sistema de turnos!")

#Menú de opciones
sistema_activo = True
while sistema_activo == True:
    print("\n--- MENÚ DE ACCIONES ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion_ingreso = input("Seleccione una opción: ")
    while not opcion_ingreso.isdigit():
        print("Error: Ingrese un número válido.")
        opcion_ingreso = input("Seleccione una opción: ")
        
    opcion_uso = int(opcion_ingreso)
    
    if opcion_uso < 1 or opcion_uso > 5:
        print("Error: Opción fuera de rango (1 a 5).")
        continue

    # --- OPCIÓN 1: RESERVAR TURNO ---
    if opcion_uso == 1:
        print("\n--- Reservar Turno ---")
        dia_str = input("Elija el día (1=Lunes, 2=Martes): ")
        while dia_str != "1" and dia_str != "2":
            print("Error: Ingrese 1 para Lunes o 2 para Martes.")
            dia_str = input("Elija el día (1=Lunes, 2=Martes): ")
            
        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha() or paciente == "":
            print("Error: El nombre debe contener solo letras.")
            paciente = input("Nombre del paciente: ")
            
        if dia_str == "1": # LUNES
            # Verificar repetido
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print(f"Error: El paciente '{paciente}' ya tiene un turno reservado para el Lunes.")
            # Guardar en el primer espacio libre
            elif lunes1 == "":
                lunes1 = paciente
                print("Turno reservado con éxito en Lunes (Turno 1).")
            elif lunes2 == "":
                lunes2 = paciente
                print("Turno reservado con éxito en Lunes (Turno 2).")
            elif lunes3 == "":
                lunes3 = paciente
                print("Turno reservado con éxito en Lunes (Turno 3).")
            elif lunes4 == "":
                lunes4 = paciente
                print("Turno reservado con éxito en Lunes (Turno 4).")
            else:
                print("No hay cupos disponibles para el día Lunes.")
                
        else: # MARTES
            # Verificar repetido
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print(f"Error: El paciente '{paciente}' ya tiene un turno reservado para el Martes.")
            # Guardar en el primer espacio libre
            elif martes1 == "":
                martes1 = paciente
                print("Turno reservado con éxito en Martes (Turno 1).")
            elif martes2 == "":
                martes2 = paciente
                print("Turno reservado con éxito en Martes (Turno 2).")
            elif martes3 == "":
                martes3 = paciente
                print("Turno reservado con éxito en Martes (Turno 3).")
            else:
                print("No hay cupos disponibles para el día Martes.")

    # --- OPCIÓN 2: CANCELAR TURNO ---
    elif opcion_uso == 2:
        print("\n--- Cancelar Turno ---")
        dia_str = input("Elija el día (1=Lunes, 2=Martes): ")
        while dia_str != "1" and dia_str != "2":
            print("Error: Ingrese 1 para Lunes o 2 para Martes.")
            dia_str = input("Elija el día (1=Lunes, 2=Martes): ")
            
        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha() or paciente == "":
            print("Error: El nombre debe contener solo letras.")
            paciente = input("Nombre del paciente a cancelar: ")
            
        encontrado = False
        
        if dia_str == "1": # LUNES
            if lunes1 == paciente:
                lunes1 = ""
                encontrado = True
            elif lunes2 == paciente:
                lunes2 = ""
                encontrado = True
            elif lunes3 == paciente:
                lunes3 = ""
                encontrado = True
            elif lunes4 == paciente:
                lunes4 = ""
                encontrado = True
        else: # MARTES
            if martes1 == paciente:
                martes1 = ""
                encontrado = True
            elif martes2 == paciente:
                martes2 = ""
                encontrado = True
            elif martes3 == paciente:
                martes3 = ""
                encontrado = True
                
        if encontrado:
            print(f"El turno de '{paciente}' fue cancelado exitosamente.")
        else:
            print(f"No se encontró ningún paciente con el nombre '{paciente}' en el día seleccionado.")

    # --- OPCIÓN 3: VER AGENDA DEL DÍA ---
    elif opcion_uso == 3:
        print("\n--- Ver Agenda ---")
        dia_str = input("Elija el día (1=Lunes, 2=Martes): ")
        while dia_str != "1" and dia_str != "2":
            print("Error: Ingrese 1 para Lunes o 2 para Martes.")
            dia_str = input("Elija el día (1=Lunes, 2=Martes): ")
            
        if dia_str == "1":
            print("\nAgenda del Lunes:")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        else:
            print("\nAgenda del Martes:")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    # --- OPCIÓN 4: VER RESUMEN GENERAL ---
    elif opcion_uso == 4:
        print("\n--- Resumen General ---")
        
        # Conteo manual de Lunes
        ocupados_lunes = 0
        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1
        disponibles_lunes = 4 - ocupados_lunes
        
        # Conteo manual de Martes
        ocupados_martes = 0
        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1
        disponibles_martes = 3 - ocupados_martes
        
        print(f"Lunes - Ocupados: {ocupados_lunes} | Disponibles: {disponibles_lunes}")
        print(f"Martes - Ocupados: {ocupados_martes} | Disponibles: {disponibles_martes}")
        
        # Determinar el día con más turnos u otorgar empate
        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Día con más turnos: Empate entre Lunes y Martes")

    # --- OPCIÓN 5: CERRAR SISTEMA ---
    elif opcion_uso == 5:
        print(f"\nSistema cerrado. Último usuario activo: {nombre_operador}!")
        break

        
        


#Ejercicio 4 — “Escape Room: La Bóveda”

#Inicializo variables iniciales
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

#Inicializo variables de control
forzar_seguidas = 0 
#Limpio pantalla y presento el juego
print("\033[H\033[2J", end="")
print("--- ESCAPE ROOM: LA BÓVEDA ---")

#Acceso del agente
nombre_agente = input("Ingrese el nombre del agente: ")
while not nombre_agente.isalpha() or nombre_agente == "":
    print("Error: El nombre debe contener solo letras y no estar vacío.")
    nombre_agente = input("Ingrese el nombre del agente: ")

print(f"\n¡Bienvenido Agente {nombre_agente}! Misión: Abrir las 3 cerraduras.")

#While principal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    #Regla de bloqueo de alarma
    if alarma and tiempo <= 3:
        break

    #Mostrar estado actual en cada turno
    print("\n========================================")
    print(f"ESTADO: Energía: {energia} | Tiempo: {tiempo} | Cerraduras Abiertas: {cerraduras_abiertas}/3")
    print(f"Código Parcial: '{codigo_parcial}' (Longitud: {len(codigo_parcial)})")
    if alarma:
        print("🚨 ¡¡¡ ALARMA ACTIVADA !!! 🚨")
    print("========================================")

    #Muestro el menu de opciones
    print("1. Forzar cerradura (Costo: -20 Energía, -2 Tiempo)")
    print("2. Hackear panel (Costo: -10 Energía, -3 Tiempo)")
    print("3. Descansar (Costo: +15 Energía, -1 Tiempo)")
    
    opcion_str = input("Seleccione su acción: ")
    while not opcion_str.isdigit():
        print("Error: Ingrese un número válido.")
        opcion_str = input("Seleccione su acción: ")
        
    opcion = int(opcion_str)
    
    if opcion < 1 or opcion > 3:
        print("Error: Opción fuera de rango (1 a 3).")
        continue

    #Opciones validadas a seleccionar

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        # Verifico regla anti-spam y se aplican las opciones de acuerdo   a las reglas
        if forzar_seguidas == 3:
            print("\n❌ ¡La cerradura se trabó! Se detectó un intento forzado repetitivo.")
            alarma = True
        else:
            if energia < 40:
                print("\n⚠️ RIESGO DE ALARMA (Energía baja) ⚠️")
                num_str = input("Elija un número de la suerte (1-3): ")
                while not num_str.isdigit() or int(num_str) < 1 or int(num_str) > 3:
                    print("Error: Ingrese un número entero entre 1 y 3.")
                    num_str = input("Elija un número de la suerte (1-3): ")
                if int(num_str) == 3:
                    print("💥 ¡Malas noticias! Activaste los sensores táctiles.")
                    alarma = True
            if not alarma:
                cerraduras_abiertas += 1
                print(f"\n🔓 ¡Éxito! Lograste forzar y abrir la cerradura.")

    elif opcion == 2:
        # Corta la racha de forzar seguidas
        forzar_seguidas = 0
        
        # Cobrar costos
        energia -= 10
        tiempo -= 3
        
        print("\n💻 Iniciando proceso de hackeo...")
        # Un bucle for de 4 pasos mostrando progreso
        for paso in range(1, 5):
            print(f"Progreso... Paso {paso}/4")
            codigo_parcial += "A"  # Se suma una letra al string en cada paso
            
        print(f"Hackeo finalizado. Código parcial actual: '{codigo_parcial}'")
        
        # Validación de apertura automática por código largo
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("🔓 ¡El descifrador superó los 8 caracteres! Se abrió 1 cerradura de forma remota.")

    elif opcion == 3:
        # Corta la racha de forzar seguidas
        forzar_seguidas = 0
        
        # Aplicar costo de tiempo fijo
        tiempo -= 1
        
        # Aplicar beneficio de energía controlando el tope máximo de 100
        energia += 15
        if energia > 100:
            energia = 100
            
        # Penalización si la alarma está encendida
        if alarma:
            energia -= 10
            print("\n🛌 Intentás descansar pero el ruido de la alarma te estresa (-10 Energía extra).")
        else:
            print("\n🛌 Descansás un momento y recuperás fuerzas.")


# --- CONDICIONES DE FIN DE JUEGO (Fuera del bucle) ---

print("\n========================================")
print("          FIN DEL JUEGO")
print("========================================")

if cerraduras_abiertas == 3:
    print(f"🏆 ¡VICTORIA! El agente {nombre_agente} abrió la bóveda con éxito.")
    print(f"Estadísticas finales -> Energía: {energia} | Tiempo restante: {tiempo}")
elif alarma and tiempo <= 3 and cerraduras_abiertas < 3:
    print(f"💀 DERROTA: El sistema se bloqueó por completo debido a la alarma activa y el poco tiempo.")
    print("La boveda quedó sellada para siempre.")
elif energia <= 0:
    print(f"💀 DERROTA: El agente {nombre_agente} se quedó sin energía y se desmayó.")
elif tiempo <= 0:
    print(f"💀 DERROTA: Se acabó el tiempo. Las fuerzas de seguridad llegaron al lugar.")

print("========================================")


#Ejercicio 5 — “Escape Room:"La Arena del Gladiador"


print("\033[H\033[2J", end="")
print("       La Arena Del Gladiador")

#Inicializo variables de chequeo y nombre del jugador (se valida)
nombre_valido = False
nombre_jugador = ""

while not nombre_valido:
    nombre_ingreso = input("Nombre del Gladiador: ")
    if nombre_ingreso != "" and nombre_ingreso.isalpha():
        nombre_jugador = nombre_ingreso
        nombre_valido = True
    else:
        print("Error: Solo se permiten letras.")

#Inicializo variables
vida_gladiador = 100 
vida_enemigo = 100
pociones_vida = 3
danio_base_a_p = 15
danio_base_enemigo = 12
turno_gladiador = True

print("\n=== INICIO DEL COMBATE ===")

#While para el combate
while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre_jugador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones_vida}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    #Validacion de la opción de Menu
    opcion_valida = False
    opcion = 0
    
    while not opcion_valida:
        entrada_opcion = input("Opción: ")
        
        if entrada_opcion.isdigit():
            opcion = int(entrada_opcion)
            if opcion == 1 or opcion == 2 or opcion == 3:
                opcion_valida = True
            else:
                print("Error: Ingrese una opción válida (1, 2 o 3).")
        else:
            print("Error: Ingrese un número válido.")
            
    #Jugadas seleccionadas (De acuerdo a la opción)
    if opcion == 1:
        if vida_enemigo < 20:
            danio_final = danio_base_a_p * 1.5  # float
            print("¡GOLPE CRÍTICO!")
        else:
            danio_final = float(danio_base_a_p)
            
        vida_enemigo = vida_enemigo - int(danio_final)
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")
        
    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("> Golpe conectado por 5 de daño")
            
    elif opcion == 3:
        if pociones_vida > 0:
            vida_gladiador = vida_gladiador + 30
            pociones_vida = pociones_vida - 1
            print(f"¡Te has curado! Tu vida actual es {vida_gladiador}.")
        else:
            print("¡No quedan pociones!")

    if vida_enemigo > 0:
        vida_gladiador = vida_gladiador - danio_base_enemigo
        print(f">> ¡El enemigo te atacó por {danio_base_enemigo} puntos de daño!")
        if vida_gladiador > 0:
            print("=== NUEVO TURNO ===")

#Final
print("\n=== FIN DEL JUEGO ===")
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")