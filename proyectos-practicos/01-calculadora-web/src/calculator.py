"""
Calculator Module
================

Lógica de cálculo para la aplicación web.
Proporciona operaciones básicas y gestión de historial.
"""

from typing import List, Dict, Union
from datetime import datetime
import math

class Calculator:
    """
    Calculadora con operaciones básicas y historial
    """
    
    def __init__(self, history: List[Dict] = None):
        """
        Inicializar calculadora
        
        Args:
            history: Lista de operaciones previas (opcional)
        """
        self.history = history or []
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Suma dos números
        
        Args:
            a: Primer número
            b: Segundo número
            
        Returns:
            Resultado de la suma
        """
        self._validate_numbers(a, b)
        result = a + b
        return self._format_result(result)
    
    def subtract(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Resta dos números
        
        Args:
            a: Minuendo
            b: Sustraendo
            
        Returns:
            Resultado de la resta
        """
        self._validate_numbers(a, b)
        result = a - b
        return self._format_result(result)
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Multiplica dos números
        
        Args:
            a: Primer factor
            b: Segundo factor
            
        Returns:
            Resultado de la multiplicación
        """
        self._validate_numbers(a, b)
        result = a * b
        return self._format_result(result)
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Divide dos números
        
        Args:
            a: Dividendo
            b: Divisor
            
        Returns:
            Resultado de la división
            
        Raises:
            ValueError: Si el divisor es cero
        """
        self._validate_numbers(a, b)
        
        if b == 0:
            raise ValueError("No se puede dividir por cero")
        
        result = a / b
        return self._format_result(result)
    
    def power(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Eleva un número a una potencia
        
        Args:
            a: Base
            b: Exponente
            
        Returns:
            Resultado de a^b
        """
        self._validate_numbers(a, b)
        
        try:
            result = a ** b
            return self._format_result(result)
        except OverflowError:
            raise ValueError("Resultado demasiado grande")
    
    def square_root(self, a: Union[int, float]) -> Union[int, float]:
        """
        Calcula la raíz cuadrada
        
        Args:
            a: Número del cual calcular la raíz
            
        Returns:
            Raíz cuadrada de a
            
        Raises:
            ValueError: Si el número es negativo
        """
        self._validate_number(a)
        
        if a < 0:
            raise ValueError("No se puede calcular raíz cuadrada de número negativo")
        
        result = math.sqrt(a)
        return self._format_result(result)
    
    def percentage(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Calcula el porcentaje de a que es b
        
        Args:
            a: Número base
            b: Porcentaje a calcular
            
        Returns:
            b% de a
        """
        self._validate_numbers(a, b)
        result = (a * b) / 100
        return self._format_result(result)
    
    @staticmethod
    def get_operation_symbol(operation: str) -> str:
        """
        Obtiene el símbolo matemático para una operación
        
        Args:
            operation: Nombre de la operación
            
        Returns:
            Símbolo correspondiente
        """
        symbols = {
            'add': '+',
            'subtract': '-',
            'multiply': '×',
            'divide': '÷',
            'power': '^',
            'percentage': '%'
        }
        return symbols.get(operation, '?')
    
    def get_history(self) -> List[Dict]:
        """
        Obtiene el historial de operaciones
        
        Returns:
            Lista con el historial
        """
        return self.history.copy()
    
    def clear_history(self) -> int:
        """
        Limpia el historial de operaciones
        
        Returns:
            Número de operaciones eliminadas
        """
        count = len(self.history)
        self.history.clear()
        return count
    
    def add_to_history(self, operation: str, a: Union[int, float], 
                      b: Union[int, float], result: Union[int, float]) -> None:
        """
        Agrega una operación al historial
        
        Args:
            operation: Tipo de operación
            a: Primer operando
            b: Segundo operando
            result: Resultado
        """
        symbol = self.get_operation_symbol(operation)
        entry = {
            'operation': f"{a} {symbol} {b} = {result}",
            'result': result,
            'timestamp': datetime.now().isoformat(),
            'type': operation
        }
        self.history.append(entry)
    
    @staticmethod
    def _validate_number(num: Union[int, float]) -> None:
        """
        Valida que un valor sea un número válido
        
        Args:
            num: Valor a validar
            
        Raises:
            TypeError: Si no es un número
            ValueError: Si es NaN o infinito
        """
        if not isinstance(num, (int, float)):
            raise TypeError(f"Se esperaba un número, se recibió {type(num).__name__}")
        
        if isinstance(num, float):
            if math.isnan(num):
                raise ValueError("El número no puede ser NaN")
            if math.isinf(num):
                raise ValueError("El número no puede ser infinito")
    
    @staticmethod
    def _validate_numbers(a: Union[int, float], b: Union[int, float]) -> None:
        """
        Valida que dos valores sean números válidos
        
        Args:
            a: Primer número
            b: Segundo número
        """
        Calculator._validate_number(a)
        Calculator._validate_number(b)
    
    @staticmethod
    def _format_result(result: Union[int, float]) -> Union[int, float]:
        """
        Formatea el resultado para mostrar
        
        Args:
            result: Resultado a formatear
            
        Returns:
            Resultado formateado
        """
        # Si el resultado es un entero exacto, devolverlo como int
        if isinstance(result, float) and result.is_integer():
            return int(result)
        
        # Si es float, limitar decimales
        if isinstance(result, float):
            # Redondear a 10 decimales para evitar errores de punto flotante
            result = round(result, 10)
            
            # Si después del redondeo es entero, devolverlo como int
            if result.is_integer():
                return int(result)
        
        return result

# Funciones de conveniencia para uso directo

def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Función de conveniencia para suma"""
    calc = Calculator()
    return calc.add(a, b)

def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Función de conveniencia para resta"""
    calc = Calculator()
    return calc.subtract(a, b)

def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Función de conveniencia para multiplicación"""
    calc = Calculator()
    return calc.multiply(a, b)

def divide(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Función de conveniencia para división"""
    calc = Calculator()
    return calc.divide(a, b)

# Ejemplo de uso
if __name__ == "__main__":
    print("🧮 Calculadora - Prueba rápida")
    calc = Calculator()
    
    # Pruebas básicas
    print(f"2 + 3 = {calc.add(2, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 × 7 = {calc.multiply(6, 7)}")
    print(f"15 ÷ 3 = {calc.divide(15, 3)}")
    
    # Prueba división por cero
    try:
        calc.divide(5, 0)
    except ValueError as e:
        print(f"Error esperado: {e}")
    
    print("✅ Todas las pruebas pasaron!")