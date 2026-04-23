"""
Test Suite para Calculadora Web
===============================

Tests unitarios usando pytest para todas las funcionalidades.
"""

import pytest
import sys
import os
import tempfile
import json
from datetime import datetime

# Agregar el directorio src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from app import app, calculator_history, get_calculator
from calculator import Calculator

class TestCalculator:
    """Tests para la clase Calculator"""
    
    def setup_method(self):
        """Configuración antes de cada test"""
        self.calc = Calculator()
    
    def test_initialization(self):
        """Test de inicialización de calculadora"""
        assert isinstance(self.calc.history, list)
        assert len(self.calc.history) == 0
    
    def test_add(self):
        """Test de suma"""
        result = self.calc.add(5, 3)
        assert result == 8
        
        result = self.calc.add(-2, 7)
        assert result == 5
        
        result = self.calc.add(0.1, 0.2)
        assert abs(result - 0.3) < 0.0001
    
    def test_subtract(self):
        """Test de resta"""
        result = self.calc.subtract(10, 3)
        assert result == 7
        
        result = self.calc.subtract(5, 8)
        assert result == -3
        
        result = self.calc.subtract(0, 0)
        assert result == 0
    
    def test_multiply(self):
        """Test de multiplicación"""
        result = self.calc.multiply(4, 5)
        assert result == 20
        
        result = self.calc.multiply(-3, 4)
        assert result == -12
        
        result = self.calc.multiply(0, 100)
        assert result == 0
    
    def test_divide(self):
        """Test de división"""
        result = self.calc.divide(15, 3)
        assert result == 5
        
        result = self.calc.divide(7, 2)
        assert result == 3.5
        
        # Test división por cero
        with pytest.raises(ValueError, match="No se puede dividir por cero"):
            self.calc.divide(10, 0)
    
    def test_power(self):
        """Test de potencia"""
        result = self.calc.power(2, 3)
        assert result == 8
        
        result = self.calc.power(5, 0)
        assert result == 1
        
        result = self.calc.power(4, 0.5)
        assert result == 2
    
    def test_square_root(self):
        """Test de raíz cuadrada"""
        result = self.calc.square_root(9)
        assert result == 3
        
        result = self.calc.square_root(16)
        assert result == 4
        
        result = self.calc.square_root(2)
        assert abs(result - 1.4142135623730951) < 0.0001
        
        # Test número negativo
        with pytest.raises(ValueError, match="No se puede calcular raíz cuadrada de número negativo"):
            self.calc.square_root(-4)
    
    def test_percentage(self):
        """Test de porcentaje"""
        result = self.calc.percentage(100, 10)
        assert result == 10
        
        result = self.calc.percentage(50, 20)
        assert result == 10
        
        result = self.calc.percentage(200, 5)
        assert result == 10
    
    def test_input_validation(self):
        """Test de validación de entrada"""
        # Test con string
        with pytest.raises(TypeError):
            self.calc.add("abc", 5)
        
        # Test con None
        with pytest.raises(TypeError):
            self.calc.multiply(None, 10)
        
        # Test con valores infinitos
        with pytest.raises(ValueError):
            self.calc._validate_number(float('inf'))
        
        # Test con NaN
        with pytest.raises(ValueError):
            self.calc._validate_number(float('nan'))
    
    def test_result_formatting(self):
        """Test de formateo de resultados"""
        # Enteros exactos deben retornarse como int
        result = self.calc.divide(10, 2)
        assert isinstance(result, int)
        assert result == 5
        
        # Decimales deben retornarse como float
        result = self.calc.divide(10, 3)
        assert isinstance(result, float)
    
    def test_history_management(self):
        """Test de manejo de historial"""
        # Inicialmente vacío
        assert len(self.calc.get_history()) == 0
        
        # Agregar operación
        self.calc.add_to_history('add', 5, 3, 8)
        history = self.calc.get_history()
        assert len(history) == 1
        assert history[0]['result'] == 8
        assert 'timestamp' in history[0]
        
        # Limpiar historial
        cleared = self.calc.clear_history()
        assert cleared == 1
        assert len(self.calc.get_history()) == 0
    
    def test_operation_symbols(self):
        """Test de símbolos de operaciones"""
        assert Calculator.get_operation_symbol('add') == '+'
        assert Calculator.get_operation_symbol('subtract') == '-'
        assert Calculator.get_operation_symbol('multiply') == '×'
        assert Calculator.get_operation_symbol('divide') == '÷'
        assert Calculator.get_operation_symbol('power') == '^'
        assert Calculator.get_operation_symbol('percentage') == '%'
        assert Calculator.get_operation_symbol('unknown') == '?'


class TestFlaskApp:
    """Tests para la aplicación Flask"""
    
    def setup_method(self):
        """Configuración antes de cada test"""
        app.config['TESTING'] = True
        app.config['SECRET_KEY'] = 'test-secret-key'
        self.client = app.test_client()
        self.app_context = app.app_context()
        self.app_context.push()
        
        # Limpiar historial antes de cada test
        calculator_history.clear()
    
    def teardown_method(self):
        """Limpieza después de cada test"""
        self.app_context.pop()
    
    def test_home_page(self):
        """Test de página principal"""
        response = self.client.get('/')
        assert response.status_code == 200
        assert b'Calculadora Web' in response.data
        assert b'calculator-container' in response.data
    
    def test_history_page(self):
        """Test de página de historial"""
        response = self.client.get('/history')
        assert response.status_code == 200
        assert b'Historial' in response.data
    
    def test_api_health(self):
        """Test del endpoint de health check"""
        response = self.client.get('/api/health')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['status'] == 'healthy'
        assert 'timestamp' in data
        assert data['version'] == '1.0.0'
    
    def test_api_calculate_add(self):
        """Test de API de suma"""
        payload = {
            'operation': 'add',
            'a': 5,
            'b': 3
        }
        
        response = self.client.post('/api/calculate',
                                   data=json.dumps(payload),
                                   content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['result'] == 8
        assert data['operation'] == 'add'
        assert 'timestamp' in data
    
    def test_api_calculate_all_operations(self):
        """Test de todas las operaciones via API"""
        test_cases = [
            {'operation': 'add', 'a': 10, 'b': 5, 'expected': 15},
            {'operation': 'subtract', 'a': 10, 'b': 3, 'expected': 7},
            {'operation': 'multiply', 'a': 4, 'b': 6, 'expected': 24},
            {'operation': 'divide', 'a': 15, 'b': 3, 'expected': 5},
            {'operation': 'power', 'a': 2, 'b': 4, 'expected': 16},
            {'operation': 'percentage', 'a': 200, 'b': 10, 'expected': 20},
        ]
        
        for case in test_cases:
            payload = {
                'operation': case['operation'],
                'a': case['a'],
                'b': case['b']
            }
            
            response = self.client.post('/api/calculate',
                                       data=json.dumps(payload),
                                       content_type='application/json')
            
            assert response.status_code == 200, f"Fallo en {case['operation']}"
            data = json.loads(response.data)
            assert data['result'] == case['expected'], f"Fallo en {case['operation']}: {data}"
    
    def test_api_calculate_square_root(self):
        """Test de raíz cuadrada via API"""
        payload = {
            'operation': 'square_root',
            'a': 16
        }
        
        response = self.client.post('/api/calculate',
                                   data=json.dumps(payload),
                                   content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['result'] == 4
    
    def test_api_calculate_invalid_operation(self):
        """Test de operación inválida"""
        payload = {
            'operation': 'invalid_op',
            'a': 5,
            'b': 3
        }
        
        response = self.client.post('/api/calculate',
                                   data=json.dumps(payload),
                                   content_type='application/json')
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_api_calculate_division_by_zero(self):
        """Test de división por cero via API"""
        payload = {
            'operation': 'divide',
            'a': 10,
            'b': 0
        }
        
        response = self.client.post('/api/calculate',
                                   data=json.dumps(payload),
                                   content_type='application/json')
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
        assert 'cero' in data['error']
    
    def test_api_calculate_missing_parameters(self):
        """Test de parámetros faltantes"""
        test_cases = [
            {},  # Sin parámetros
            {'operation': 'add'},  # Sin números
            {'a': 5, 'b': 3},  # Sin operación
            {'operation': 'add', 'a': 5},  # Sin segundo número
        ]
        
        for payload in test_cases:
            response = self.client.post('/api/calculate',
                                       data=json.dumps(payload),
                                       content_type='application/json')
            
            assert response.status_code == 400
            data = json.loads(response.data)
            assert 'error' in data
    
    def test_api_calculate_invalid_numbers(self):
        """Test de números inválidos"""
        payload = {
            'operation': 'add',
            'a': 'not_a_number',
            'b': 3
        }
        
        response = self.client.post('/api/calculate',
                                   data=json.dumps(payload),
                                   content_type='application/json')
        
        assert response.status_code == 400
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_api_history_empty(self):
        """Test de historial vacío"""
        response = self.client.get('/api/history')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert 'history' in data
        assert len(data['history']) == 0
    
    def test_api_history_with_operations(self):
        """Test de historial con operaciones"""
        # Realizar algunas operaciones
        operations = [
            {'operation': 'add', 'a': 5, 'b': 3},
            {'operation': 'multiply', 'a': 4, 'b': 6},
            {'operation': 'subtract', 'a': 10, 'b': 2}
        ]
        
        for op in operations:
            self.client.post('/api/calculate',
                           data=json.dumps(op),
                           content_type='application/json')
        
        # Verificar historial
        response = self.client.get('/api/history')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert len(data['history']) == 3
        
        # Verificar orden (más reciente primero)
        assert data['history'][0]['result'] == 8  # última: 10 - 2
        assert data['history'][1]['result'] == 24  # 4 * 6
        assert data['history'][2]['result'] == 8  # primera: 5 + 3
    
    def test_api_clear_history(self):
        """Test de limpieza de historial"""
        # Agregar algunas operaciones
        payload = {'operation': 'add', 'a': 5, 'b': 3}
        self.client.post('/api/calculate',
                        data=json.dumps(payload),
                        content_type='application/json')
        
        # Verificar que hay historial
        response = self.client.get('/api/history')
        data = json.loads(response.data)
        assert len(data['history']) == 1
        
        # Limpiar historial
        response = self.client.delete('/api/history')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['message'] == 'History cleared'
        assert data['cleared_count'] == 1
        
        # Verificar que el historial está vacío
        response = self.client.get('/api/history')
        data = json.loads(response.data)
        assert len(data['history']) == 0
    
    def test_error_handlers(self):
        """Test de manejadores de error"""
        # 404 para página inexistente
        response = self.client.get('/page_that_does_not_exist')
        assert response.status_code == 404
        
        # 404 para API endpoint inexistente
        response = self.client.get('/api/nonexistent')
        assert response.status_code == 404
        data = json.loads(response.data)
        assert 'error' in data
    
    def test_invalid_json(self):
        """Test de JSON inválido"""
        response = self.client.post('/api/calculate',
                                   data='invalid json',
                                   content_type='application/json')
        
        assert response.status_code == 400


class TestEdgeCases:
    """Tests para casos extremos y edge cases"""
    
    def setup_method(self):
        """Configuración antes de cada test"""
        self.calc = Calculator()
    
    def test_very_large_numbers(self):
        """Test con números muy grandes"""
        result = self.calc.add(1e10, 1e10)
        assert result == 2e10
        
        result = self.calc.multiply(1e6, 1e6)
        assert result == 1e12
    
    def test_very_small_numbers(self):
        """Test con números muy pequeños"""
        result = self.calc.add(1e-10, 1e-10)
        assert abs(result - 2e-10) < 1e-15
        
        result = self.calc.multiply(1e-5, 1e-5)
        assert abs(result - 1e-10) < 1e-15
    
    def test_floating_point_precision(self):
        """Test de precisión de punto flotante"""
        result = self.calc.add(0.1, 0.2)
        # Verificar que el resultado está cerca de 0.3 (problemas de punto flotante)
        assert abs(result - 0.3) < 0.0001
        
        result = self.calc.subtract(1.0, 0.9)
        assert abs(result - 0.1) < 0.0001
    
    def test_negative_zero(self):
        """Test con cero negativo"""
        result = self.calc.add(-0.0, 0.0)
        assert result == 0.0
        
        result = self.calc.multiply(-0.0, 5)
        assert result == 0.0
    
    def test_operation_chaining(self):
        """Test de encadenamiento de operaciones"""
        result1 = self.calc.add(5, 3)  # 8
        result2 = self.calc.multiply(result1, 2)  # 16
        result3 = self.calc.divide(result2, 4)  # 4
        
        assert result3 == 4
    
    def test_history_with_complex_operations(self):
        """Test de historial con operaciones complejas"""
        operations = [
            ('add', 1, 1, 2),
            ('multiply', 3, 3, 9),
            ('power', 2, 8, 256),
            ('square_root', 16, None, 4)
        ]
        
        for op, a, b, expected in operations:
            self.calc.add_to_history(op, a, b, expected)
        
        history = self.calc.get_history()
        assert len(history) == 4
        
        # Verificar que todas las operaciones están registradas
        operation_types = [h['type'] for h in history]
        assert 'add' in operation_types
        assert 'multiply' in operation_types
        assert 'power' in operation_types


if __name__ == '__main__':
    # Ejecutar tests con pytest
    pytest.main([__file__, '-v', '--tb=short'])