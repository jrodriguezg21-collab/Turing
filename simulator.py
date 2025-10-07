from turing_machine import TuringMachine

class Simulator:
    """
    Controla la interacción del usuario y los modos de ejecución de la Máquina de Turing.
    """
    def __init__(self, config_filepath: str):
        """
        Inicializa el simulador cargando la Máquina de Turing.
        """
        try:
            self.tm = TuringMachine(config_filepath)
            print(f"Máquina de Turing '{self.tm.name}' cargada exitosamente.")
        except FileNotFoundError:
            print(f"ERROR: Archivo de configuración no encontrado en: {config_filepath}")
            self.tm = None
        except Exception as e:
            print(f"ERROR al cargar la configuración de la MT: {e}")
            self.tm = None
            
    def display_current_state(self):
        """
        Muestra el estado actual, la posición del cabezal y el contenido de la cinta.
        """
        if not self.tm or not self.tm.tape:
            return

        state, tape_repr, head_pos = self.tm.get_configuration()
        
        print("\n--- CONFIGURACIÓN ACTUAL ---")
        print(f"Estado: {state}")
        print(f"Posición del Cabezal: {head_pos}")
        print("Cinta:")
        print(tape_repr)
        print("----------------------------\n")

    def run_step_by_step(self, input_string: str):
        """
        Modo paso a paso: el usuario presiona Enter para cada paso.
        """
        print("\n--- INICIANDO MODO PASO A PASO ---")
        try:
            self.tm.load_input(input_string)
        except ValueError as e:
            print(f"ERROR DE ENTRADA: {e}")
            return
            
        step_count = 0
        while not self.tm.is_halted:
            step_count += 1
            print(f"Paso {step_count}:")
            self.display_current_state()
            
            # Pausa interactiva
            user_input = input("Presiona [Enter] para el siguiente paso, o [Q] para salir: ").strip().lower()
            if user_input == 'q':
                break
                
            # Ejecutar el paso
            self.tm.run_step()
            
        self.finalize_execution(step_count)

    def run_automatic(self, input_string: str, step_limit: int = 1000):
        """
        Modo automático: ejecuta hasta la detención o límite de pasos.
        """
        print("\n--- INICIANDO MODO AUTOMÁTICO ---")
        try:
            self.tm.load_input(input_string)
        except ValueError as e:
            print(f"ERROR DE ENTRADA: {e}")
            return
            
        step_count = 0
        while not self.tm.is_halted and step_count < step_limit:
            self.tm.run_step()
            step_count += 1
            
        # Muestra el estado final
        self.display_current_state()
        self.finalize_execution(step_count, step_limit)

    def finalize_execution(self, total_steps: int, step_limit: int = None):
        """
        Muestra el resultado final (aceptado/rechazado) e historial (trazas).
        """
        print("\n==================================")
        if self.tm.is_halted:
            if self.tm.accepted:
                print("RESULTADO: CADENA ACEPTADA [cite: 37]")
            else:
                print("RESULTADO: CADENA RECHAZADA (Detención en estado no final) [cite: 37]")
        elif step_limit and total_steps >= step_limit:
            print(f"RESULTADO: RECHAZADA (Límite de {step_limit} pasos alcanzado - Posible BUCLE) [cite: 35]")
        else:
             print("RESULTADO: EJECUCIÓN INTERRUMPIDA POR EL USUARIO.")

        print(f"Pasos totales: {total_steps}")
        print("==================================")
        
        # Opcionalmente, mostrar las trazas (historial) [cite: 38]
        # Para evitar una salida muy larga, solo mostramos el conteo o a petición
        # print("\n--- Trazas de la Configuración ---")
        # for step, config in enumerate(self.tm.history):
        #     print(f"Paso {step+1}: {config[0]} @ Pos {config[2]} -> {config[1].replace('\n',' ')}")
        # print("---------------------------------\n")

    def run_cli(self):
        """
        Bucle principal de la interfaz de línea de comandos.
        """
        if not self.tm:
            return

        while True:
            print("\n--- MENÚ PRINCIPAL ---")
            print("1. Ejecutar en Modo Automático")
            print("2. Ejecutar en Modo Paso a Paso")
            print("3. Salir")
            choice = input("Elige una opción: ").strip()

            if choice == '1' or choice == '2':
                input_str = input("Introduce la cadena de entrada (ej: 0011): ").strip()
                
                if choice == '1':
                    self.run_automatic(input_str)
                elif choice == '2':
                    self.run_step_by_step(input_str)

            elif choice == '3':
                print("Saliendo del simulador. ¡Buen trabajo!")
                break
            else:
                print("Opción no válida. Intenta de nuevo.")

# Ejemplo de uso (simulador de pruebas)
if __name__ == '__main__':
    # Asegúrate de que 'mt_0n1n.json' exista con el formato definido.
    # Necesitarás crear este archivo antes de ejecutar.
    simulator = Simulator('mt_0n1n.json') 
    simulator.run_cli()