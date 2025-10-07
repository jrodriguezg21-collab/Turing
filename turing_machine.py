import json
from tape import Tape # Asume que 'tape.py' está en el mismo directorio
from transition_function import TransitionFunction # Asume que 'transition_function.py' está en el mismo directorio

class TuringMachine:
    """
    Simulador principal de la Máquina de Turing.
    Contiene la definición formal, la cinta, y el motor de simulación.
    """
    def __init__(self, config_filepath: str):
        """
        Carga la definición de la MT desde un archivo de configuración (JSON).
        """
        with open(config_filepath, 'r') as f:
            config = json.load(f)
            
            self.name = config.get('name', 'Máquina Sin Nombre') # Carga el nombre del JSON
            
        # 1. Definición Formal (Q, Sigma, Gamma, q0, B, F)
        self.Q = set(config['Q']) # Conjunto de estados [cite: 10]
        self.Sigma = set(config['Sigma']) # Alfabeto de entrada [cite: 11]
        self.Gamma = set(config['Gamma']) # Alfabeto de la cinta [cite: 12]
        self.q0 = config['q0'] # Estado inicial [cite: 15]
        self.B = config['B'] # Símbolo en blanco [cite: 16]
        self.F = set(config['F']) # Conjunto de estados finales (aceptación) [cite: 17]
        
        # 2. Función de Transición (delta)
        # La clase TransitionFunction se encarga de almacenar 'delta' [cite: 13]
        self.delta = TransitionFunction(config['transitions']) 
        
        # 3. Estado de la Simulación
        self.current_state = self.q0
        self.tape = None # Se inicializa al cargar la entrada
        self.history = [] # Para almacenar las trazas (historial de configuraciones) 
        self.is_halted = False # Indica si la máquina se detuvo
        self.accepted = False # Indica si la cadena fue aceptada 

    def load_input(self, input_string: str):
        """
        Prepara la MT para una nueva ejecución cargando la cinta.
        """
        # Validar que la cadena de entrada solo contenga símbolos de Sigma
        if not all(sym in self.Sigma for sym in input_string):
             raise ValueError("La cadena de entrada contiene símbolos no permitidos en el Alfabeto de Entrada (Sigma).")

        self.tape = Tape(input_string, self.B)
        self.current_state = self.q0
        self.history = []
        self.is_halted = False
        self.accepted = False

    def get_configuration(self) -> tuple:
        """
        Devuelve la configuración actual (estado, contenido de la cinta, posición del cabezal).
        Útil para el historial y la visualización.
        """
        # Retornamos el estado, una representación de la cinta y la posición del cabezal
        return (self.current_state, str(self.tape), self.tape.head_position)

    def run_step(self) -> bool:
        """
        Ejecuta un único paso de la simulación.
        :return: True si la máquina se detuvo después de este paso (aceptación o rechazo), False en caso contrario.
        """
        if self.is_halted:
            return True # Ya se detuvo, no hacer nada más
        
        # 1. Leer y Guardar Configuración (para trazas)
        read_symbol = self.tape.read()
        self.history.append(self.get_configuration())

        # 2. Buscar Transición
        transition = self.delta.get_transition(self.current_state, read_symbol)

        if transition:
            # Transición encontrada: (nuevo_estado, simbolo_a_escribir, movimiento)
            next_state, write_symbol, movement = transition
            
            # 3. Aplicar Transición
            self.tape.write(write_symbol) # Escribir [cite: 13]
            self.tape.move(movement)     # Mover [cite: 13]
            self.current_state = next_state # Cambiar de estado [cite: 13]
            
            # 4. Verificar Detención (Aceptación o Rechazo por Bucle/Límite lo gestiona el Simulador)
            if self.current_state in self.F:
                self.is_halted = True
                self.accepted = True
            
        else:
            # No hay transición definida (Detención por Rechazo)
            self.is_halted = True
            self.accepted = False # Rechazada por detención en estado no final
            
        return self.is_halted