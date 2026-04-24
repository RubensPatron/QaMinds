"""
Calculadora Web - Aplicación Flask
==================================

Aplicación web que proporciona:
- Interfaz web para calculadora
- API REST para cálculos
- Historial de operaciones (en memoria del proceso)
"""

import os
from datetime import datetime

from calculator import Calculator
from flask import Flask, jsonify, render_template, request

# Crear aplicación Flask
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

# Configuración
app.config["DEBUG"] = os.environ.get("FLASK_ENV") == "development"

# Historial compartido (en memoria del proceso)
# Cada entrada: {"operation": str, "result": number, "timestamp": str}
calculator_history: list = []


def get_calculator() -> Calculator:
    """Obtiene una calculadora vinculada al historial del proceso."""
    return Calculator(calculator_history)


@app.route("/")
def index():
    """Página principal de la calculadora"""
    return render_template("index.html")


@app.route("/history")
def history():
    """Página de historial de cálculos"""
    return render_template("history.html", history=list(reversed(calculator_history)))


# API REST Endpoints

VALID_BINARY_OPS = {"add", "subtract", "multiply", "divide", "power", "percentage"}
VALID_UNARY_OPS = {"square_root"}


def _perform_operation(calc: Calculator, operation: str, a, b):
    """Ejecuta la operación sobre la calculadora."""
    dispatch = {
        "add": lambda: calc.add(a, b),
        "subtract": lambda: calc.subtract(a, b),
        "multiply": lambda: calc.multiply(a, b),
        "divide": lambda: calc.divide(a, b),
        "power": lambda: calc.power(a, b),
        "percentage": lambda: calc.percentage(a, b),
        "square_root": lambda: calc.square_root(a),
    }
    return dispatch[operation]()


@app.route("/api/calculate", methods=["POST"])
def api_calculate():
    """Endpoint para realizar cálculos."""
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({"error": "No JSON data provided"}), 400

        operation = data.get("operation")
        a = data.get("a")
        b = data.get("b")

        if operation is None:
            return jsonify({"error": "Operation is required"}), 400

        if operation not in VALID_BINARY_OPS and operation not in VALID_UNARY_OPS:
            return jsonify({"error": "Invalid operation"}), 400

        if a is None:
            return jsonify({"error": "Parameter 'a' is required"}), 400

        if operation in VALID_BINARY_OPS and b is None:
            return jsonify({"error": "Parameter 'b' is required"}), 400

        if not isinstance(a, (int, float)) or isinstance(a, bool):
            return jsonify({"error": "Invalid numbers"}), 400

        if operation in VALID_BINARY_OPS:
            if not isinstance(b, (int, float)) or isinstance(b, bool):
                return jsonify({"error": "Invalid numbers"}), 400

        calc = get_calculator()
        result = _perform_operation(calc, operation, a, b)

        symbol = calc.get_operation_symbol(operation)
        if operation in VALID_UNARY_OPS:
            operation_str = f"{symbol}({a}) = {result}"
        else:
            operation_str = f"{a} {symbol} {b} = {result}"

        history_entry = {
            "operation": operation,
            "expression": operation_str,
            "result": result,
            "timestamp": datetime.now().isoformat(),
            "type": operation,
        }

        calculator_history.append(history_entry)
        return jsonify(history_entry)

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception:
        return jsonify({"error": "Internal server error"}), 500


@app.route("/api/history", methods=["GET"])
def api_get_history():
    """Obtener historial (más reciente primero)."""
    history_reversed = list(reversed(calculator_history))
    return jsonify({"history": history_reversed, "count": len(calculator_history)})


@app.route("/api/history", methods=["DELETE"])
def api_clear_history():
    """Limpiar historial."""
    cleared_count = len(calculator_history)
    calculator_history.clear()
    return jsonify({"message": "History cleared", "cleared_count": cleared_count})


@app.route("/api/health", methods=["GET"])
def api_health():
    """Health check endpoint."""
    return jsonify(
        {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
        }
    )


# Error handlers


@app.errorhandler(404)
def not_found(error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Endpoint not found"}), 404
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_error(error):
    if request.path.startswith("/api/"):
        return jsonify({"error": "Internal server error"}), 500
    return render_template("500.html"), 500


# Template filters


@app.template_filter("datetime")
def datetime_filter(timestamp):
    """Formatear timestamp para mostrar en templates"""
    if isinstance(timestamp, str):
        dt = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    return timestamp


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_ENV") == "development"

    print("🚀 Iniciando Calculadora Web...")
    print(f"📍 URL: http://localhost:{port}")
    print(f"🔧 Debug Mode: {debug}")

    app.run(host="0.0.0.0", port=port, debug=debug)
