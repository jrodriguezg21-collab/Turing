class TransitionFunction:
    """
    Almacena y gestiona la función de transición (delta) de la MT.
    La estructura interna es:
    {
        'estado_actual': {
            'simbolo_leido': ('nuevo_estado', 'simbolo_a_escribir', 'movimiento'),
            ...
        },
        ...
    }
    """
    def __init__(self, transitions_list: list):
        """
        Inicializa la función de transición a partir de una lista de reglas.
        :param transitions_list: Lista de tuplas/listas con formato: 
                                 [estado_actual, simbolo_leido, nuevo_estado, simbolo_a_escribir, movimiento]
        """
        self.transitions = {}
        self._load_transitions(transitions_list)

    def _load_transitions(self, transitions_list: list):
        """
        Procesa la lista de reglas y las organiza en el diccionario anidado.
        """
        for rule in transitions_list:
            # Aseguramos que la regla tenga 5 elementos
            if len(rule) != 5:
                raise ValueError(f"Regla de transición inválida: {rule}. Debe tener 5 elementos.")
            
            # Desempaquetamos los elementos
            current_state, read_symbol, next_state, write_symbol, movement = rule
            
            # Creamos la estructura si el estado no existe
            if current_state not in self.transitions:
                self.transitions[current_state] = {}
            
            # Guardamos la transición. La clave es el símbolo leído.
            self.transitions[current_state][read_symbol] = (next_state, write_symbol, movement)

    def get_transition(self, state: str, symbol: str) -> tuple or None:
        """
        Busca la transición para un estado y un símbolo dados.
        :param state: El estado actual de la MT.
        :param symbol: El símbolo leído de la cinta.
        :return: Una tupla (nuevo_estado, simbolo_a_escribir, movimiento) o None si no hay transición.
        """
        # 1. Buscamos el estado actual
        state_rules = self.transitions.get(state)
        
        if state_rules is None:
            # El estado actual no tiene reglas definidas
            return None
            
        # 2. Buscamos la regla específica para el símbolo leído
        transition_rule = state_rules.get(symbol)
        
        return transition_rule