class Tape:
    """
    Representa la cinta infinita de la Máquina de Turing, 
    simulada usando un diccionario.
    """
    def __init__(self, input_string: str, blank_symbol: str = 'B'):
        """
        Inicializa la cinta.
        :param input_string: La cadena inicial a escribir en la cinta.
        :param blank_symbol: El símbolo en blanco (ej. '_', 'B').
        """
        self.blank_symbol = blank_symbol
        # El diccionario almacena solo las celdas que NO contienen el símbolo en blanco.
        # Key: posición (int), Value: símbolo (str)
        self.tape = {}
        # Inicializamos el cabezal en la posición 0
        self.head_position = 0 

        # Escribir la cadena de entrada en las posiciones 0, 1, 2, ...
        for i, symbol in enumerate(input_string):
            self.tape[i] = symbol
        
    def read(self) -> str:
        """
        Lee el símbolo en la posición actual del cabezal.
        Si la posición no está en el diccionario, es el símbolo en blanco.
        """
        return self.tape.get(self.head_position, self.blank_symbol)

    def write(self, symbol: str):
        """
        Escribe un símbolo en la posición actual del cabezal.
        Si el símbolo a escribir es el símbolo en blanco, lo eliminamos 
        del diccionario (para mantener la simulación eficiente).
        """
        if symbol == self.blank_symbol:
            if self.head_position in self.tape:
                del self.tape[self.head_position]
        else:
            self.tape[self.head_position] = symbol

    def move(self, direction: str):
        """
        Mueve el cabezal a la izquierda ('L') o a la derecha ('R').
        :param direction: 'L' para izquierda o 'R' para derecha.
        """
        if direction == 'R':
            self.head_position += 1
        elif direction == 'L':
            self.head_position -= 1
        # Se pueden agregar validaciones para asegurar que la dirección sea L o R.
        
    def __str__(self) -> str:
        """
        Representación de la cinta para visualizar el estado actual.
        Útil para el modo paso a paso y la traza[cite: 34, 38].
        """
        # Determinar el rango de la cinta a mostrar
        min_idx = min(self.tape.keys()) if self.tape else 0
        max_idx = max(self.tape.keys()) if self.tape else 0

        # Asegurarse de que el cabezal esté en el rango de visualización
        render_start = min(min_idx, self.head_position - 5) 
        render_end = max(max_idx, self.head_position + 5)
        
        # Construir la representación de la cinta
        content = []
        pointer = []
        for i in range(render_start, render_end + 1):
            symbol = self.tape.get(i, self.blank_symbol)
            content.append(symbol)
            
            # Marcar la posición del cabezal
            if i == self.head_position:
                pointer.append('^')
            else:
                pointer.append(' ')
        
        tape_str = " ".join(content)
        pointer_str = " ".join(pointer)
        
        return f"\n{tape_str}\n{pointer_str}"