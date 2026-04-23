"""
Step Definitions para API REST de Calculadora
===========================================

Steps para testing BDD de la API REST usando requests.
"""

from behave import given, when, then
import requests
import json
from urllib.parse import urljoin
import concurrent.futures
from datetime import datetime

# Configuración base

BASE_URL = "http://localhost:5000"

def get_api_url(endpoint):
    """Construir URL completa para endpoint"""
    return urljoin(BASE_URL, endpoint)

# Background steps

@given('que el servidor de la calculadora está ejecutándose')
def step_servidor_ejecutandose(context):
    """Verificar que el servidor está disponible"""
    try:
        response = requests.get(BASE_URL, timeout=5)
        assert response.status_code == 200, f"Servidor no responde: {response.status_code}"
    except requests.exceptions.RequestException as e:
        raise AssertionError(f"No se puede conectar al servidor: {e}")

@given('que la API REST está disponible')
def step_api_disponible(context):
    """Verificar que la API está disponible"""
    try:
        response = requests.get(get_api_url("/api/health"), timeout=5)
        assert response.status_code == 200, f"API health check falló: {response.status_code}"
        
        data = response.json()
        assert data.get('status') == 'healthy', f"API no está healthy: {data}"
    except requests.exceptions.RequestException as e:
        raise AssertionError(f"API no disponible: {e}")

@given('que la API de calculadora está disponible')
def step_api_calculadora_disponible(context):
    """Verificar que la API está disponible y respondiendo"""
    step_api_disponible(context)

# Request steps

@when('envío GET a "{endpoint}"')
def step_enviar_get(context, endpoint):
    """Enviar petición GET a endpoint"""
    session = getattr(context, 'session', requests)
    context.response = session.get(
        get_api_url(endpoint),
        timeout=5
    )

@when('envío POST a "{endpoint}" con payload')
def step_enviar_post_con_payload(context, endpoint):
    """Enviar POST con payload JSON del texto del escenario"""
    try:
        payload = json.loads(context.text)
        context.request_data = payload
    except json.JSONDecodeError as e:
        raise AssertionError(f"Payload JSON inválido: {e}")
    
    session = getattr(context, 'session', requests)
    context.response = session.post(
        get_api_url(endpoint),
        json=payload,
        headers={'Content-Type': 'application/json'},
        timeout=5
    )

@when('envío DELETE a "{endpoint}"')
def step_enviar_delete(context, endpoint):
    """Enviar petición DELETE a endpoint"""
    session = getattr(context, 'session', requests)
    context.response = session.delete(
        get_api_url(endpoint),
        timeout=5
    )

# Response verification steps

@then('debería recibir status code {status_code:d}')
def step_recibir_status_code(context, status_code):
    """Verificar el status code de la respuesta"""
    actual_status = context.response.status_code
    assert actual_status == status_code, \
        f"Status code esperado {status_code}, recibido {actual_status}. " \
        f"Response: {context.response.text}"

@then('el resultado debería ser {expected_result:f}')
def step_resultado_deberia_ser_float(context, expected_result):
    """Verificar que el resultado float es el esperado"""
    try:
        response_data = context.response.json()
        actual_result = response_data.get('result')
        
        # Convertir a float para comparación
        actual_result = float(actual_result)
        
        assert abs(actual_result - expected_result) < 0.0001, \
            f"Resultado esperado {expected_result}, recibido {actual_result}"
            
    except json.JSONDecodeError:
        raise AssertionError(f"Respuesta no es JSON válido: {context.response.text}")
    except (KeyError, TypeError):
        raise AssertionError(f"No se encontró 'result' en la respuesta: {context.response.text}")

@then('el resultado debería ser {expected_result:d}')
def step_resultado_deberia_ser_int(context, expected_result):
    """Verificar que el resultado entero es el esperado"""
    try:
        response_data = context.response.json()
        actual_result = response_data.get('result')
        
        # Comparar como números
        assert float(actual_result) == float(expected_result), \
            f"Resultado esperado {expected_result}, recibido {actual_result}"
            
    except json.JSONDecodeError:
        raise AssertionError(f"Respuesta no es JSON válido: {context.response.text}")
    except (KeyError, TypeError):
        raise AssertionError(f"No se encontró 'result' en la respuesta: {context.response.text}")

@then('el response debería contener "{key}": "{expected_value}"')
def step_response_contiene_key_value(context, key, expected_value):
    """Verificar que la respuesta contiene key: value específicos"""
    try:
        response_data = context.response.json()
        
        assert key in response_data, f"Key '{key}' no encontrada en la respuesta"
        
        actual_value = str(response_data[key])
        assert actual_value == expected_value, \
            f"Para key '{key}': esperado '{expected_value}', recibido '{actual_value}'"
            
    except json.JSONDecodeError:
        raise AssertionError(f"Respuesta no es JSON válido: {context.response.text}")

@then('el response debería contener el timestamp')
def step_response_contiene_timestamp(context):
    """Verificar que la respuesta contiene un timestamp válido"""
    try:
        response_data = context.response.json()
        
        assert 'timestamp' in response_data, "No se encontró 'timestamp' en la respuesta"
        
        timestamp = response_data['timestamp']
        
        # Verificar que es una fecha válida (formato ISO)
        try:
            datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        except ValueError:
            raise AssertionError(f"Timestamp inválido: {timestamp}")
            
    except json.JSONDecodeError:
        raise AssertionError(f"Respuesta no es JSON válido: {context.response.text}")

def cleanup_session(context):
    """Limpiar la sesión después de las pruebas"""
    if hasattr(context, 'session'):
        context.session.close()
        timeout=5
    )

@when('envío una petición POST a "/api/calculate" con datos inválidos')
def step_enviar_post_datos_invalidos(context):
    """Enviar petición con datos inválidos desde tabla"""
    # Construir datos desde la tabla del scenario
    data = {}
    for row in context.table:
        key = row['parámetro']
        value = row['valor']
        
        # Mantener valores "null" como None
        if value.lower() == 'null':
            data[key] = None
        elif value == '':
            data[key] = ''
        else:
            try:
                # Intentar conversión numérica
                float_val = float(value)
                data[key] = int(float_val) if float_val.is_integer() else float_val
            except ValueError:
                data[key] = value
    
    context.request_data = data
    
    session = getattr(context, 'session', requests)
    context.response = session.post(
        get_api_url("/api/calculate"),
        json=data,
        headers={'Content-Type': 'application/json'},
        timeout=5
    )

# History API steps

@when('envío una petición GET a "/api/history"')
def step_get_history(context):
    """Obtener historial de operaciones"""
    session = getattr(context, 'session', requests)
    context.response = session.get(
        get_api_url("/api/history"),
        timeout=5
    )

@when('envío una petición DELETE a "/api/history"')
def step_delete_history(context):
    """Limpiar historial de operaciones"""
    session = getattr(context, 'session', requests)
    context.response = session.delete(
        get_api_url("/api/history"),
        timeout=5
    )

# Single number operations

@when('envío una petición POST a "/api/calculate" con número {number:f} para operación "{operation}"')
def step_post_operacion_simple(context, number, operation):
    """Realizar operación con un solo número"""
    data = {
        'operation': operation,
        'num1': number
    }
    
    context.request_data = data
    
    session = getattr(context, 'session', requests)
    context.response = session.post(
        get_api_url("/api/calculate"),
        json=data,
        headers={'Content-Type': 'application/json'},
        timeout=5
    )

# Response validation steps

@then('debería recibir una respuesta con código de estado {status_code:d}')
def step_verificar_codigo_estado(context, status_code):
    """Verificar código de estado HTTP"""
    assert context.response.status_code == status_code, \
        f"Código esperado: {status_code}, recibido: {context.response.status_code}"

@then('la respuesta debería contener el resultado {expected_result:f}')
def step_verificar_resultado(context, expected_result):
    """Verificar resultado de la operación"""
    response_data = context.response.json()
    
    assert 'result' in response_data, "Respuesta no contiene 'result'"
    
    result = response_data['result']
    
    # Comparación con tolerancia para decimales
    if isinstance(result, (int, float)) and isinstance(expected_result, (int, float)):
        assert abs(result - expected_result) < 0.0001, \
            f"Resultado esperado: {expected_result}, recibido: {result}"
    else:
        assert result == expected_result, \
            f"Resultado esperado: {expected_result}, recibido: {result}"

@then('la respuesta debería tener el formato JSON correcto')
def step_verificar_formato_json(context):
    """Verificar que la respuesta tiene formato JSON válido"""
    try:
        data = context.response.json()
        assert isinstance(data, dict), "Respuesta no es un objeto JSON válido"
    except json.JSONDecodeError:
        raise AssertionError("Respuesta no es JSON válido")

@then('la respuesta debería incluir los campos "{expected_fields}"')
def step_verificar_campos_respuesta(context, expected_fields):
    """Verificar campos específicos en la respuesta"""
    response_data = context.response.json()
    fields = [field.strip() for field in expected_fields.split(',')]
    
    for field in fields:
        assert field in response_data, f"Campo '{field}' no encontrado en respuesta"

@then('el campo "result" debería ser {expected_result}')
def step_verificar_campo_result(context, expected_result):
    """Verificar valor específico del campo result"""
    response_data = context.response.json()
    result = response_data.get('result')
    
    # Conversión apropiada de tipos
    if expected_result.lower() == 'null':
        assert result is None, f"Result esperado null, recibido: {result}"
    elif expected_result.startswith('"') and expected_result.endswith('"'):
        expected_str = expected_result[1:-1]  # Remover comillas
        assert result == expected_str, f"Result esperado: {expected_str}, recibido: {result}"
    else:
        try:
            expected_num = float(expected_result)
            if expected_num.is_integer():
                expected_num = int(expected_num)
            assert result == expected_num, f"Result esperado: {expected_num}, recibido: {result}"
        except ValueError:
            assert str(result) == expected_result, f"Result esperado: {expected_result}, recibido: {result}"

# Error validation steps

@then('la respuesta debería contener un error')
def step_verificar_error_presente(context):
    """Verificar que la respuesta contiene un error"""
    response_data = context.response.json()
    assert 'error' in response_data, "Respuesta no contiene campo 'error'"
    assert response_data['error'], "Campo 'error' está vacío"

@then('el mensaje de error debería ser "{expected_error}"')
def step_verificar_mensaje_error(context, expected_error):
    """Verificar mensaje de error específico"""
    response_data = context.response.json()
    error_message = response_data.get('error', '')
    
    assert expected_error in error_message, \
        f"Error esperado: '{expected_error}', recibido: '{error_message}'"

@then('la respuesta debería contener un mensaje de validación')
def step_verificar_mensaje_validacion(context):
    """Verificar que hay mensaje de validación o error"""
    response_data = context.response.json()
    has_error = 'error' in response_data and response_data['error']
    has_message = 'message' in response_data and response_data['message']
    
    assert has_error or has_message, \
        "Respuesta no contiene mensaje de error o validación"

# History validation steps

@then('el historial debería contener {count:d} operaciones')
def step_verificar_cantidad_historial(context, count):
    """Verificar cantidad de operaciones en historial"""
    response_data = context.response.json()
    
    if 'history' in response_data:
        history = response_data['history']
        assert len(history) == count, \
            f"Historial esperado: {count} operaciones, encontrado: {len(history)}"
    elif 'operations' in response_data:
        operations = response_data['operations']
        assert len(operations) == count, \
            f"Operaciones esperadas: {count}, encontradas: {len(operations)}"
    else:
        raise AssertionError("Respuesta no contiene 'history' ni 'operations'")

@then('la primera operación debería ser "{expected_operation}"')
def step_verificar_primera_operacion(context, expected_operation):
    """Verificar la primera operación en el historial"""
    response_data = context.response.json()
    
    # Buscar lista de operaciones
    operations = response_data.get('history', response_data.get('operations', []))
    
    assert len(operations) > 0, "No hay operaciones en el historial"
    
    first_operation = operations[0]
    
    # La operación puede estar en diferentes campos
    if isinstance(first_operation, dict):
        operation_str = first_operation.get('expression', 
                      first_operation.get('operation', 
                      str(first_operation)))
    else:
        operation_str = str(first_operation)
    
    assert expected_operation in operation_str, \
        f"Primera operación esperada: '{expected_operation}', encontrada: '{operation_str}'"

@then('el historial debería estar vacío')
def step_verificar_historial_vacio(context):
    """Verificar que el historial está vacío"""
    response_data = context.response.json()
    
    operations = response_data.get('history', response_data.get('operations', []))
    assert len(operations) == 0, f"Historial no está vacío: {len(operations)} operaciones"

# Multiple operations workflow steps

@given('que he realizado las siguientes operaciones')
def step_realizar_operaciones_multiples(context):
    """Realizar múltiples operaciones desde tabla"""
    context.operations_performed = []
    
    session = getattr(context, 'session', requests)
    
    for row in context.table:
        operation = row['operación']
        num1 = float(row['num1'])
        num2 = float(row['num2'])
        
        data = {
            'operation': operation,
            'num1': num1,
            'num2': num2
        }
        
        response = session.post(
            get_api_url("/api/calculate"),
            json=data,
            headers={'Content-Type': 'application/json'},
            timeout=5
        )
        
        assert response.status_code == 200, \
            f"Error realizando operación {operation}: {response.status_code}"
        
        context.operations_performed.append(data)
    
    # La última respuesta queda disponible para verificaciones posteriores
    context.response = response

# Performance and edge case steps

@then('la respuesta debería recibirse en menos de {max_time:f} segundos')
def step_verificar_tiempo_respuesta(context, max_time):
    """Verificar tiempo de respuesta"""
    if hasattr(context, 'response'):
        response_time = context.response.elapsed.total_seconds()
        assert response_time < max_time, \
            f"Respuesta tomó {response_time}s, máximo permitido: {max_time}s"

@then('la respuesta debería manejar números decimales correctamente')
def step_verificar_decimales(context):
    """Verificar manejo correcto de decimales"""
    response_data = context.response.json()
    result = response_data.get('result')
    
    if isinstance(result, float):
        # Verificar que no hay problemas de precisión extremos
        assert abs(result) < 1e10, f"Resultado fuera de rango razonable: {result}"
        
        # Verificar que no hay NaN o infinito
        import math
        assert not math.isnan(result), "Resultado es NaN"
        assert not math.isinf(result), "Resultado es infinito"

@then('debería poder realizar cálculos con números grandes')
def step_verificar_numeros_grandes(context):
    """Verificar manejo de números grandes"""
    response_data = context.response.json()
    result = response_data.get('result')
    
    # Verificar que el resultado es válido y manejable
    assert result is not None, "Resultado es None para números grandes"
    assert isinstance(result, (int, float)), f"Resultado no es numérico: {type(result)}"

# Content-Type validation

@then('la respuesta debería tener Content-Type "application/json"')
def step_verificar_content_type(context):
    """Verificar Content-Type de la respuesta"""
    content_type = context.response.headers.get('content-type', '')
    assert 'application/json' in content_type, \
        f"Content-Type esperado: application/json, recibido: {content_type}"

# Request validation

@when('envío una petición con Content-Type incorrecto')
def step_enviar_content_type_incorrecto(context):
    """Enviar petición con Content-Type incorrecto"""
    data = "operation=add&num1=5&num2=3"  # Form data en lugar de JSON
    
    session = getattr(context, 'session', requests)
    context.response = session.post(
        get_api_url("/api/calculate"),
        data=data,
        headers={'Content-Type': 'application/x-www-form-urlencoded'},
        timeout=5
    )

@when('envío una petición POST vacía a "/api/calculate"')
def step_enviar_post_vacia(context):
    """Enviar petición POST sin datos"""
    session = getattr(context, 'session', requests)
    context.response = session.post(
        get_api_url("/api/calculate"),
        json={},
        headers={'Content-Type': 'application/json'},
        timeout=5
    )

@when('envío una petición GET a "/api/calculate"')
def step_enviar_get_calculate(context):
    """Enviar GET a endpoint que requiere POST"""
    session = getattr(context, 'session', requests)
    context.response = session.get(
        get_api_url("/api/calculate"),
        timeout=5
    )