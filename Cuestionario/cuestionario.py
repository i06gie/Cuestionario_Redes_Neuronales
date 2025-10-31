# ----------------- Importaciones -----------------
import tkinter as tk         # Importa Tkinter para crear la interfaz gráfica
import os                    # Importa os para comprobar si existen archivos (imágenes)

# ----------------- Configuración básica -----------------

RUTA_LOGO            = "Logo_de_la_Univesidad_de_la_Salle_(Bogotá).svg.png"  # Ruta del archivo de imagen del logo
IMAGEN_INCORRECTA    = "Screenshot 2025-10-30 181847.png"                    # Ruta de la imagen para respuesta incorrecta
IMAGEN_NO_SELECCION  = "Screenshot 2025-10-30 182929.png"                     # Ruta de la imagen cuando no se selecciona opción

COLOR_FONDO          = "#FFF1D6"  # Color de fondo principal de la app
COLOR_BOTON          = "#FF6D6E"  # Color de los botones
COLOR_TEXTO_BOTON    = "white"    # Color del texto dentro de los botones

# ----------------- Banco de preguntas -----------------

# Cada tupla tiene: (texto de la pregunta, lista de 4 opciones, índice de la opción correcta)
lista_preguntas = [
    ("1. ¿Qué es una red neuronal artificial?",
     ["a) Un conjunto de computadoras conectadas entre sí",
      "b) Un modelo matemático inspirado en el cerebro humano",
      "c) Un sistema operativo inteligente",
      "d) Un programa que almacena datos"], 1),

    ("2. ¿Cuál es el propósito principal de una red neuronal?",
     ["a) Guardar archivos en la nube",
      "b) Resolver problemas mediante el aprendizaje a partir de datos",
      "c) Sustituir completamente la función humana",
      "d) Crear gráficos en 3D"], 1),

    ("3. ¿Qué elemento de una red neuronal se compara con las neuronas del cerebro humano?",
     ["a) Los sensores", "b) Compuertas lógicas", "c) Cables", "d) Los nodos"], 3),

    ("4. ¿Cuál describe mejor el aprendizaje de una red neuronal?",
     ["a) Guardan los datos sin modificar",
      "b) Ajustan pesos internos según ejemplos",
      "c) Reciben instrucciones precisas para cada caso",
      "d) Repiten siempre lo mismo"], 1),

    ("5. ¿Cuál de las siguientes tareas puede realizar una red neuronal?",
     ["a) Renderizar objetos 3D", "b) Cocinar alimentos",
      "c) Recargar baterías", "d) Traducir idiomas"], 3),

    ("6. ¿Qué se necesita para entrenar una red neuronal?",
     ["a) Bases de datos y ejemplos", "b) Acceso amplio al internet",
      "c) Hardware veloz", "d) Un teclado nuevo"], 0),

    ("7. ¿Qué diferencia a una red neuronal de un programa tradicional?",
      ["a) Funciona con y sin internet", "b) No requiere programadores",
       "c) No requiere energía", "d) Puede aprender de la experiencia"], 3),

    ("8. ¿Cuál es la función principal de las 'Capas ocultas'?",
     ["a) Mostrar resultados directos", "b) Hacer filtro de entrada",
      "c) Representar relaciones y aprender patrones",
      "d) Almacenar información temporal"], 2),

    ("9. ¿Cómo ayuda Batch Normalization al entrenamiento?",
     ["a) Corrige internal covariate shift",
      "b) Mejora la geometría del paisaje de optimización",
      "c) Introduce ruido en mini-batches",
      "d) Aumenta notablemente la capacidad"], 1),

    ("10. ¿Qué permite usar tasas de aprendizaje más altas y acelerar el entrenamiento?",
     ["a) Inicialización Xavier/He", "b) Normalización por lotes (BatchNorm)",
      "c) Aumento de datos", "d) Dropout"], 1),
]

# ----------------- Clase principal de la aplicación -----------------

class Cuestionario:  # Define la clase que maneja toda la app
    def __init__(self, ventana_principal):  # Método que se ejecuta al crear la clase
        self.ventana = ventana_principal                                       # Guarda la ventana principal
        self.ventana.title("Cuestionario simple")                              # Pone el título de la ventana
        self.ventana.configure(bg=COLOR_FONDO)                                 # Aplica el color de fondo
        self.ventana.geometry("870x528+200+120")                               # Fija tamaño y posición de la ventana

        self.fuente_boton    = ("Century Gothic", 11)                          # Fuente para botones
        self.fuente_normal   = ("Century Gothic", 15)                          # Fuente para textos normales
        self.fuente_negrita  = ("Century Gothic", 15, "bold")                  # Fuente para textos en negrita
        self.fuente_pregunta = ("Century Gothic", 15, "bold")                  # Fuente para el enunciado de la pregunta

        # ----------------- Pantalla de inicio -----------------

        self.marco_inicio = tk.Frame(self.ventana, bg=COLOR_FONDO)             # Crea un contenedor para la pantalla de inicio
        self.marco_inicio.pack(fill="both", expand=True)                       # Muestra el contenedor ocupando toda la ventana

        self.caja_inicio = tk.Frame(self.marco_inicio, bg=COLOR_FONDO)         # Crea un cuadro interno para centrar contenido
        self.caja_inicio.place(relx=0.5, rely=0.5, anchor="center")            # Centra el cuadro en la pantalla

        if os.path.isfile(RUTA_LOGO):                                          # Verifica si el archivo del logo existe
            try:                                                               # Intenta cargarlo y ajustarlo de tamaño
                imagen = tk.PhotoImage(file=RUTA_LOGO)                         # Carga la imagen del logo
                max_ancho, max_alto = 360, 120                                 # Define tamaño máximo permitido
                if imagen.width() > max_ancho or imagen.height() > max_alto:   # Comprueba si es más grande que el máximo
                    factor = max(1, int(max(imagen.width()/max_ancho,          # Calcula factor entero de reducción
                                              imagen.height()/max_alto)))
                    imagen = imagen.subsample(factor, factor)                  # Reduce la imagen con ese factor
                self.imagen_logo = imagen                                      # Guarda referencia para que no se libere de memoria
                tk.Label(self.caja_inicio, image=self.imagen_logo,             # Crea etiqueta con el logo
                         bg=COLOR_FONDO).pack(pady=(0, 10))                    # La muestra con margen inferior
            except Exception:                                                  # Si falla la carga del logo
                tk.Label(self.caja_inicio, text="(Logo no disponible)",        # Muestra texto de aviso
                         font=self.fuente_normal, bg=COLOR_FONDO).pack(pady=(0, 10))
        else:                                                                  # Si no existe el archivo del logo
            tk.Label(self.caja_inicio, text="(Logo no encontrado)",            # Muestra texto de aviso
                     font=self.fuente_normal, bg=COLOR_FONDO).pack(pady=(0, 10))

        tk.Label(self.caja_inicio,                                            # Muestra nombres del equipo
                 text="• Angie De Los Rios\n• Angel Vasquez\n• Julián Rojas",
                 font=self.fuente_normal, bg=COLOR_FONDO, justify="center").pack(pady=(0, 6))

        tk.Label(self.caja_inicio, text="Asignatura:",                         
                 font=self.fuente_negrita, bg=COLOR_FONDO).pack()
        tk.Label(self.caja_inicio, text="Estructuras Discretas",               
                 font=self.fuente_normal, bg=COLOR_FONDO).pack(pady=(0, 6))

        tk.Label(self.caja_inicio, text="Docente:",                            
                 font=self.fuente_negrita, bg=COLOR_FONDO).pack()
        tk.Label(self.caja_inicio, text="Mary Rubiano",                        
                 font=self.fuente_normal, bg=COLOR_FONDO).pack(pady=(0, 12))

        tk.Button(self.caja_inicio,                                           # Botón que inicia el cuestionario
                  text="Iniciar cuestionario",
                  command=self.mostrar_preguntas,                              # Al pulsar, cambia a la pantalla de preguntas
                  bg=COLOR_BOTON, fg=COLOR_TEXTO_BOTON,                        # Colores del botón
                  activebackground=COLOR_BOTON, activeforeground=COLOR_TEXTO_BOTON,
                  font=self.fuente_boton).pack()

        # ----------------- Pantalla del cuestionario -----------------

        self.marco_preguntas = tk.Frame(self.ventana, bg=COLOR_FONDO)          # Contenedor para las preguntas y opciones

        self.indice_pregunta     = 0                                           # Índice de la pregunta actual (empieza en 0)
        self.puntaje             = 0                                           # Puntuación inicial
        self.opcion_seleccionada = tk.IntVar(value=-1)                         # Variable que guarda la opción elegida (-1: ninguna)

        self.caja_pregunta = tk.Frame(self.marco_preguntas, bg=COLOR_FONDO)    # Caja centrada para el contenido del quiz
        self.caja_pregunta.place(relx=0.5, rely=0.5, anchor="center")          # Centra la caja en la ventana

        self.etiqueta_pregunta = tk.Label(self.caja_pregunta, text="",         # Etiqueta para mostrar el enunciado
                                          font=self.fuente_pregunta,           # Fuente grande en negrita
                                          wraplength=600,                       # Ajuste de línea a 600px
                                          bg=COLOR_FONDO, justify="center")     # Fondo y alineación centrada
        self.etiqueta_pregunta.pack(pady=(0, 10))                              # Muestra etiqueta con margen inferior

        self.marco_opciones = tk.Frame(self.caja_pregunta, bg=COLOR_FONDO)     # Contenedor para las opciones (radiobuttons)
        self.marco_opciones.pack()                                             # Lo muestra

        self.botones_opcion = []                                               # Lista para guardar los botones de opción
        for valor in range(4):                                                 # Crea 4 opciones (0,1,2,3)
            boton = tk.Radiobutton(self.marco_opciones, text="",               # Crea un radiobutton sin texto aún
                                   variable=self.opcion_seleccionada,          # Vinculado a la variable que guarda la selección
                                   value=valor,                                 # Valor que representa cada opción
                                   font=self.fuente_normal,                    # Fuente de las opciones
                                   anchor="w", justify="left",                  # Alineación a la izquierda
                                   bg=COLOR_FONDO,                             # Mismo color de fondo
                                   selectcolor=COLOR_FONDO,                    # Color del circulito seleccionado
                                   activebackground=COLOR_FONDO)               # Color cuando está activo
            boton.pack(fill="x", pady=3)                                       # Muestra el botón ocupando el ancho
            self.botones_opcion.append(boton)                                  # Guarda el botón en la lista

        self.marco_info = tk.Frame(self.caja_pregunta, bg=COLOR_FONDO)         # Contenedor para info de pregunta y puntaje
        self.marco_info.pack(pady=(8, 6))                                      # Lo muestra con márgenes

        self.etiqueta_numero = tk.Label(self.marco_info,                        # Texto "Pregunta X/Total"
                                        text=f"Pregunta 1/{len(lista_preguntas)}",
                                        font=self.fuente_negrita, bg=COLOR_FONDO)
        self.etiqueta_numero.pack(side="left", padx=(0, 10))                   # Lo coloca a la izquierda con espacio

        self.etiqueta_puntaje = tk.Label(self.marco_info,                       # Texto de la puntuación actual
                                         text=f"Puntuación: {self.puntaje}",
                                         font=self.fuente_negrita, bg=COLOR_FONDO)
        self.etiqueta_puntaje.pack(side="left")                                # Lo coloca a la izquierda

        self.boton_siguiente = tk.Button(self.caja_pregunta,                    # Botón para pasar a la siguiente pregunta
                                         text="Siguiente",
                                         command=self.siguiente_pregunta,       # Llama al método que valida y avanza
                                         bg=COLOR_BOTON, fg=COLOR_TEXTO_BOTON,  # Colores del botón
                                         activebackground=COLOR_BOTON,
                                         activeforeground=COLOR_TEXTO_BOTON,
                                         font=self.fuente_boton)
        self.boton_siguiente.pack()                                             # Muestra el botón

    # ----------------- Cambio a vista de preguntas -----------------
    def mostrar_preguntas(self):                                               # Muestra la pantalla del cuestionario
        self.marco_inicio.forget()                                             # Oculta la pantalla de inicio
        self.marco_preguntas.pack(fill="both", expand=True)                    # Muestra la pantalla de preguntas
        self.actualizar_pantalla()                                             # Carga la primera pregunta y opciones

    # ----------------- Actualiza textos y estado -----------------
    def actualizar_pantalla(self):                                             # Actualiza pregunta, opciones y marcadores
        texto, opciones, _ = lista_preguntas[self.indice_pregunta]             # Obtiene datos de la pregunta actual
        self.etiqueta_pregunta.config(text=texto)                              # Muestra el texto de la pregunta
        for idx, texto_opcion in enumerate(opciones):                          # Recorre las 4 opciones
            self.botones_opcion[idx].config(text=texto_opcion)                 # Asigna el texto a cada radiobutton
        self.opcion_seleccionada.set(-1)                                       # Reinicia la selección (ninguna)
        self.etiqueta_numero.config(                                           # Actualiza el contador de pregunta
            text=f"Pregunta {self.indice_pregunta+1}/{len(lista_preguntas)}")
        self.etiqueta_puntaje.config(text=f"Puntuación: {self.puntaje}")       # Actualiza la puntuación en pantalla

    # ----------------- Popup de imagen (error / sin selección) -----------------
    def mostrar_popup_imagen(self, ruta_imagen, ancho=460, alto=360, duracion_ms=1500):  # Muestra un popup con imagen
        ventana_popup = tk.Toplevel(self.ventana)                              # Crea una ventana emergente
        ventana_popup.configure(bg=COLOR_FONDO)                                # Fondo igual al de la app
        ventana_popup.resizable(False, False)                                  # Evita redimensionar el popup

        self.ventana.update_idletasks()                                        # Actualiza medidas/posición de la ventana principal
        x, y = self.ventana.winfo_x(), self.ventana.winfo_y()                  # Obtiene coordenadas de la ventana principal
        ventana_popup.geometry(f"{ancho}x{alto}+{x + 200}+{y + 80}")           # Coloca el popup con un desplazamiento fijo

        if os.path.isfile(ruta_imagen):                                        # Comprueba si la imagen existe
            try:                                                               # Intenta cargarla y ajustarla
                imagen = tk.PhotoImage(file=ruta_imagen)                       # Carga la imagen
                max_w, max_h = ancho - 60, alto - 60                           # Tamaño máximo dentro del popup
                if imagen.width() > max_w or imagen.height() > max_h:          # Si es muy grande
                    factor = max(1, int(max(imagen.width()/max_w,              # Calcula factor de reducción entero
                                              imagen.height()/max_h)))
                    imagen = imagen.subsample(factor, factor)                  # Reduce la imagen
                ventana_popup.imagen = imagen                                  # Guarda referencia para evitar que se borre
                tk.Label(ventana_popup, image=ventana_popup.imagen,            # Crea una etiqueta con la imagen
                        bg=COLOR_FONDO).pack(expand=True)                      # La muestra centrada
            except Exception:                                                  # Si hubo problema al cargar
                tk.Label(ventana_popup, text="(No se pudo mostrar la imagen)", # Muestra aviso de error
                        bg=COLOR_FONDO, font=self.fuente_normal).pack(expand=True)
        else:                                                                  # Si no existe el archivo de imagen
            tk.Label(ventana_popup, text="(Imagen no encontrada)",             # Muestra aviso
                    bg=COLOR_FONDO, font=self.fuente_normal).pack(expand=True)

        ventana_popup.after(duracion_ms, ventana_popup.destroy)                # Cierra el popup automáticamente al pasar el tiempo
        ventana_popup.transient(self.ventana)                                  # Mantiene el popup por delante de la ventana principal
        ventana_popup.grab_set()                                               # Bloquea interacción con la ventana principal
        self.ventana.wait_window(ventana_popup)                                # Espera hasta que se cierre el popup

    # ----------------- Ventana final de resultado -----------------
    def mostrar_resultado_final(self):                                         # Muestra un popup con la puntuación final
        ancho, alto = 460, 360                                                 # Define tamaño del popup final
        ventana_final = tk.Toplevel(self.ventana)                              # Crea la ventana final
        ventana_final.configure(bg=COLOR_FONDO)                                # Aplica color de fondo
        ventana_final.title("Resultado final")                                  # Título de la ventana final
        ventana_final.resizable(False, False)                                  # No permite cambiar tamaño

        self.ventana.update_idletasks()                                        # Asegura medidas actualizadas
        x, y = self.ventana.winfo_x(), self.ventana.winfo_y()                  # Toma posición de la ventana principal
        ventana_final.geometry(f"{ancho}x{alto}+{x + 200}+{y + 80}")           # Coloca el popup en la misma zona que los otros

        caja_final = tk.Frame(ventana_final, bg=COLOR_FONDO)                   # Crea un contenedor centrado
        caja_final.place(relx=0.5, rely=0.5, anchor="center")                  # Lo posiciona al centro

        tk.Label(caja_final, text="Fin del cuestionario",                      # Título del popup final
                 font=("Century Gothic", 15, "bold"),
                 fg=COLOR_BOTON, bg=COLOR_FONDO, justify="center").pack(pady=(10, 5))

        tk.Label(caja_final,                                                   # Texto con la puntuación obtenida
                 text=f"Puntuación: {self.puntaje}/{len(lista_preguntas)}",
                 font=("Century Gothic", 12),
                 fg="black", bg=COLOR_FONDO, justify="center").pack(pady=(5, 15))

        tk.Button(caja_final,                                                  # Botón para cerrar la ventana final
                  text="Cerrar",
                  command=ventana_final.destroy,
                  bg=COLOR_BOTON, fg=COLOR_TEXTO_BOTON,
                  font=self.fuente_boton).pack()

        ventana_final.transient(self.ventana)                                  # Mantiene la ventana final al frente
        ventana_final.grab_set()                                               # Bloquea la ventana principal
        self.ventana.wait_window(ventana_final)                                # Espera a que el usuario cierre la ventana final

    # ----------------- Lógica del botón "Siguiente" -----------------
    def siguiente_pregunta(self):                                              # Se ejecuta al pulsar el botón "Siguiente"
        valor_elegido = self.opcion_seleccionada.get()                         # Lee la opción elegida (-1 si ninguna)

        if valor_elegido == -1:                                                # Si no eligió ninguna opción
            self.mostrar_popup_imagen(IMAGEN_NO_SELECCION)                     # Muestra imagen de "no selección"
            return                                                             # Sale del método sin avanzar

        indice_correcto = lista_preguntas[self.indice_pregunta][2]             # Obtiene el índice de la respuesta correcta
        if valor_elegido != indice_correcto:                                   # Si la respuesta es incorrecta
            self.mostrar_popup_imagen(IMAGEN_INCORRECTA)                       # Muestra la imagen de error
        else:                                                                  # Si la respuesta es correcta
            self.puntaje += 1                                                  # Suma 1 punto al puntaje

        if self.indice_pregunta == len(lista_preguntas) - 1:                   # Si esta era la última pregunta
            self.mostrar_resultado_final()                                     # Muestra la ventana final
            self.boton_siguiente.config(state="disabled")                      # Deshabilita el botón "Siguiente"
            return                                                             # Termina el método

        self.indice_pregunta += 1                                              # Avanza al siguiente índice de pregunta
        self.actualizar_pantalla()                                             # Actualiza los textos en pantalla

# ----------------- Punto de entrada de la app -----------------

if __name__ == "__main__":                 # Solo se ejecuta si este archivo es el principal
    ventana = tk.Tk()                      # Crea la ventana principal de Tkinter
    app = Cuestionario(ventana)            # Crea una instancia del cuestionario y la conecta a la ventana
    ventana.mainloop()                     # Inicia el bucle de eventos (mantiene la app abierta)
