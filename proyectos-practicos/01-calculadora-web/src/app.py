"""
Calculadora Web - Aplicación Flask
==================================

Aplicación web que proporciona:
- Interfaz web para calculadora
- API REST para cálculos
- Historial de operaciones por sesión
"""

from flask import Flask, request, jsonify, render_template, session
from datetime import datetime
import os
from calculator import Calculator

# Crear aplicación Flask
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Configuración
app.config['DEBUG'] = os.environ.get('FLASK_ENV') == 'development'

def get_calculator():
    """Obtiene la calculadora de la sesión o crea una nueva"""
    if 'calculator_history' not in session:
        session['calculator_history'] = []
    return Calculator(session['calculator_history'])

@app.route('/')
def index():
    """Página principal de la calculadora"""
    return render_template('index.html')

@app.route('/history')
def history():
    """Página de historial de cálculos"""
    history = session.get('calculator_history', [])
    return render_template('history.html', history=history)

# API REST Endpoints

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    """
    Endpoint para realizar cálculos
    
    Request JSON:
    {
        "operation": "add|subtract|multiply|divide",
        "a": number,
        "b": number
    }
    
    Response JSON:
    {
        "result": number,
        "operation": "string",
        "timestamp": "ISO string"
    }
    """
    try:
        data = request.get_json()
        
        # Validar entrada
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        operation = data.get('operation')
        a = data.get('a')
        b = data.get('b')
        
        # Validaciones
        if operation not in ['add', 'subtract', 'multiply', 'divide']:
            return jsonify({'error': 'Invalid operation'}), 400
        
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            return jsonify({'error': 'Invalid numbers'}), 400
        
        # Realizar cálculo
        calc = get_calculator()
        
        if operation == 'add':
            result = calc.add(a, b)
        elif operation == 'subtract':
            result = calc.subtract(a, b)
        elif operation == 'multiply':
            result = calc.multiply(a, b)
        elif operation == 'divide':
            result = calc.divide(a, b)
        
        # Guardar en historial de sesión
        operation_str = f"{a} {calc.get_operation_symbol(operation)} {b} = {result}"
        history_entry = {
            'operation': operation_str,
            'result': result,
            'timestamp': datetime.now().isoformat()
        }
        
        if 'calculator_history' not in session:
            session['calculator_history'] = []
        
        session['calculator_history'].append(history_entry)
        session.modified = True
        
        return jsonify(history_entry)
        
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/history', methods=['GET'])
def api_get_history():
    """
    Obtener historial de cálculos de la sesión
    
    Response JSON:
    {
        "history": [...],
        "count": number
    }
    """
    history = session.get('calculator_history', [])
    return jsonify({
        'history': history,
        'count': len(history)
    })

@app.route('/api/history', methods=['DELETE'])
def api_clear_history():
    """
    Limpiar historial de la sesión
    
    Response JSON:
    {
        "message": "History cleared",
        "cleared_count": number
    }
    """
    history_count = len(session.get('calculator_history', []))
    session.pop('calculator_history', None)
    session.modified = True
    
    return jsonify({
        'message': 'History cleared',
        'cleared_count': history_count
    })

@app.route('/api/health', methods=['GET'])
def api_health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

# Error handlers

@app.errorhandler(404)
def not_found(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Endpoint not found'}), 404
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    if request.path.startswith('/api/'):
        return jsonify({'error': 'Internal server error'}), 500
    return render_template('500.html'), 500

# Template filters

@app.template_filter('datetime')
def datetime_filter(timestamp):
    """Formatear timestamp para mostrar en templates"""
    if isinstance(timestamp, str):
        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        return dt.strftime('%Y-%m-%d %H:%M:%S')
    return timestamp

if __name__ == '__main__':
    # Configuración para desarrollo 
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print(f"🚀 Iniciando Calculadora Web...")
    print(f"📍 URL: http://localhost:{port}")
    print(f"🔧 Debug Mode: {debug}")
    
    app.run(
        host='0.0.0.0',
        port=port, 
        debug=debug
    )