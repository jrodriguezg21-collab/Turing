import unittest
from turing_machine import TuringMachine
# Nota: La clase Simulator tiene el método run_automatic, pero usaremos run_step
# de TuringMachine directamente para una prueba más "unitaria".

# Definimos el límite de pasos para detectar bucles
STEP_LIMIT = 50 
CONFIG_FILE = 'mt_0n1n.json' # ¡Asegúrate de que exista!

class TestTuringMachine(unittest.TestCase):
    
    def setUp(self):
        """Prepara la Máquina de Turing antes de cada prueba."""
        try:
            self.tm = TuringMachine(CONFIG_FILE)
        except Exception as e:
            # Si falla la carga, la prueba fallará, lo cual es correcto.
            raise Exception(f"Fallo al cargar la MT para la prueba: {e}")

    def run_tm_and_check(self, input_string: str, expected_acceptance: bool):
        """Función auxiliar para ejecutar la MT y verificar el resultado."""
        self.tm.load_input(input_string)
        steps = 0
        
        while not self.tm.is_halted and steps < STEP_LIMIT:
            self.tm.run_step()
            steps += 1
            
        # 1. Verifica la detención por límite (si no se detuvo antes)
        if steps >= STEP_LIMIT and not self.tm.is_halted:
            self.fail(f"La MT alcanzó el límite de {STEP_LIMIT} pasos en '{input_string}' (posible bucle).")

        # 2. Verifica el resultado final
        self.assertEqual(self.tm.accepted, expected_acceptance, 
                         f"Prueba fallida para '{input_string}'. Esperado: {'Aceptada' if expected_acceptance else 'Rechazada'}, Obtenido: {'Aceptada' if self.tm.accepted else 'Rechazada'}.")


    # --- Casos de Aceptación (Lenguaje L = {0^n 1^n}) ---
    
    def test_empty_string(self):
        """Caso 1: Cadena vacía (n=0) - Debe Aceptar."""
        self.run_tm_and_check("", True) # El lenguaje 0^n 1^n incluye el caso n=0.

    def test_minimum_valid(self):
        """Caso 2: '01' (n=1) - Debe Aceptar."""
        self.run_tm_and_check("01", True)

    def test_valid_case_0011(self):
        """Caso 3: '0011' (n=2) - Debe Aceptar."""
        self.run_tm_and_check("0011", True)

    def test_longer_valid_case(self):
        """Caso Adicional: '000111' (n=3) - Debe Aceptar."""
        self.run_tm_and_check("000111", True)


    # --- Casos de Rechazo (Inclusión o Balance incorrecto) ---
    
    def test_imbalanced_more_zeros(self):
        """Caso 4: '001' (sobran 0s) - Debe Rechazar."""
        # Se detendrá en q3 antes de llegar al 'B' o en un estado de no aceptación.
        self.run_tm_and_check("001", False) 

    def test_imbalanced_more_ones(self):
        """Caso Adicional: '011' (sobran 1s) - Debe Rechazar."""
        # Se detendrá al buscar el segundo '0' en q0.
        self.run_tm_and_check("011", False)

    # --- Casos de Rechazo (Estructura incorrecta) ---
    
    def test_wrong_order(self):
        """Caso 5: '1100' (orden incorrecto para 0^n 1^n) - Debe Rechazar."""
        # La MT se detendrá en q0 al leer '1' al inicio.
        self.run_tm_and_check("1100", False)

    def test_invalid_symbols(self):
        """Caso Adicional: '0011A' (símbolo fuera de Sigma) - Debe Rechazar (Error de carga/Input)."""
        # Esta prueba debe fallar al cargar la entrada, según la lógica en load_input.
        with self.assertRaises(ValueError):
            self.tm.load_input("0011A")

# Para ejecutar las pruebas:
if __name__ == '__main__':
    # Esto ejecutaría todas las pruebas definidas en la clase TestTuringMachine
    unittest.main(argv=['first-arg-is-ignored'], exit=False)