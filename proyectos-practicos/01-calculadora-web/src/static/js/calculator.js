/**
 * Calculadora Web - JavaScript Frontend
 * ====================================
 *
 * Maneja toda la lógica de interfaz de usuario para la calculadora web.
 * Incluye operaciones, historial, y comunicación con API REST.
 */

class CalculatorApp {
  constructor() {
    this.display = document.getElementById('display');
    this.expressionDisplay = document.querySelector('#expression-display small');
    this.resultDisplay = document.getElementById('result-display');
    this.currentExpression = '';
    this.history = [];
    this.lastResult = null;
    this.waitingForOperand = false;
    this.pendingCalculation = null;

    this.initializeEventListeners();
    this.loadHistory();

    // Mostrar mensaje de bienvenida
    this.showStatus('Calculadora lista', 'success');
  }

  /**
     * Inicializar event listeners para teclado y botones
     */
  initializeEventListeners() {
    // Event listener para teclado
    document.addEventListener('keydown', (event) => {
      this.handleKeyPress(event);
    });

    // Prevenir que el display sea editable
    this.display.addEventListener('input', (event) => {
      event.preventDefault();
    });

    // Focus en el display para capturar teclas
    this.display.focus();
  }

  /**
     * Manejar pulsaciones de teclado
     */
  handleKeyPress(event) {
    const key = event.key;

    // Números
    if (/[0-9]/.test(key)) {
      event.preventDefault();
      this.addToExpression(key);
    }

    // Operadores
    else if (key === '+') {
      event.preventDefault();
      this.addToExpression('+');
    }
    else if (key === '-') {
      event.preventDefault();
      this.addToExpression('-');
    }
    else if (key === '*') {
      event.preventDefault();
      this.addToExpression('×');
    }
    else if (key === '/') {
      event.preventDefault();
      this.addToExpression('÷');
    }
    else if (key === '%') {
      event.preventDefault();
      this.addToExpression('%');
    }

    // Acciones especiales
    else if (key === 'Enter' || key === '=') {
      event.preventDefault();
      this.calculateResult();
    }
    else if (key === 'Escape') {
      event.preventDefault();
      this.clearCalculator();
    }
    else if (key === 'Backspace') {
      event.preventDefault();
      this.backspace();
    }
    else if (key === '.') {
      event.preventDefault();
      this.addToExpression('.');
    }
    else if (key === '(') {
      event.preventDefault();
      this.addToExpression('(');
    }
    else if (key === ')') {
      event.preventDefault();
      this.addToExpression(')');
    }
  }

  /**
     * Agregar símbolo o número a la expresión
     */
  addToExpression(value) {
    const operators = ['+', '-', '×', '÷', '%'];

    // Si acabamos de calcular un resultado, empezar nueva expresión con números
    if (this.waitingForOperand && /[0-9.]/.test(value)) {
      this.currentExpression = value;
      this.waitingForOperand = false;
    }
    // Si acabamos de calcular y agregamos operador, usar el último resultado
    else if (this.waitingForOperand && operators.includes(value)) {
      this.currentExpression = this.lastResult + ' ' + value + ' ';
      this.waitingForOperand = false;
    }
    // Agregar a la expresión actual
    else {
      // Evitar operadores consecutivos
      if (operators.includes(value) && this.currentExpression.slice(-2, -1) !== ' ') {
        this.currentExpression += ' ' + value + ' ';
      }
      // Números y puntos decimales
      else if (/[0-9.]/.test(value)) {
        this.currentExpression += value;
      }
      // Paréntesis
      else if (['(', ')'].includes(value)) {
        this.currentExpression += value;
      }
    }

    this.updateDisplay();
  }

  /**
     * Actualizar el display con la expresión actual
     */
  updateDisplay() {
    if (this.currentExpression === '') {
      this.display.value = '0';
    } else {
      this.display.value = this.currentExpression;
    }

    this.expressionDisplay.textContent = this.currentExpression || '';
  }

  /**
     * Borrar último carácter
     */
  backspace() {
    if (this.currentExpression.length > 0) {
      // Si el último carácter es un espacio (después de operador), borrar 3 chars
      if (this.currentExpression.slice(-1) === ' ') {
        this.currentExpression = this.currentExpression.slice(0, -3);
      } else {
        this.currentExpression = this.currentExpression.slice(0, -1);
      }
    }

    this.updateDisplay();
    this.waitingForOperand = false;
  }

  /**
     * Limpiar calculadora completamente
     */
  clearCalculator() {
    this.currentExpression = '';
    this.lastResult = null;
    this.waitingForOperand = false;
    this.pendingCalculation = null;

    this.display.value = '0';
    this.expressionDisplay.textContent = '';
    this.resultDisplay.textContent = '';

    this.showStatus('Calculadora limpia', 'info');
  }

  /**
     * Cambiar signo del número actual
     */
  toggleSign() {
    if (this.currentExpression) {
      // Buscar el último número en la expresión
      const parts = this.currentExpression.split(' ');
      const lastPart = parts[parts.length - 1];

      if (/^-?\d*\.?\d+$/.test(lastPart)) {
        // Es un número, cambiar signo
        const newNumber = lastPart.startsWith('-')
          ? lastPart.substring(1)
          : '-' + lastPart;

        parts[parts.length - 1] = newNumber;
        this.currentExpression = parts.join(' ');
        this.updateDisplay();
      }
    } else if (this.lastResult !== null) {
      // Cambiar signo del último resultado
      this.lastResult = -this.lastResult;
      this.currentExpression = this.lastResult.toString();
      this.updateDisplay();
    }
  }

  /**
     * Calcular resultado de la expresión actual
     */
  async calculateResult() {
    if (!this.currentExpression.trim()) {
      this.showStatus('Ingresa una expresión para calcular', 'warning');
      return;
    }

    try {
      // Parsear la expresión para enviar a la API
      const calculation = this.parseExpression(this.currentExpression);

      if (!calculation) {
        this.showStatus('Expresión inválida', 'error');
        return;
      }

      this.showStatus('Calculando...', 'info');

      // Enviar a la API
      const response = await fetch('/api/calculate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(calculation),
      });

      const data = await response.json();

      if (response.ok) {
        this.lastResult = data.result;
        this.resultDisplay.textContent = '= ' + data.result;

        // Actualizar historial
        this.addToHistory({
          expression: this.currentExpression,
          result: data.result,
          timestamp: data.timestamp,
        });

        this.waitingForOperand = true;
        this.showStatus('Cálculo completado', 'success');

      } else {
        this.showStatus(data.error || 'Error en el cálculo', 'error');
        this.resultDisplay.textContent = 'Error';
      }

    } catch (error) {
      console.error('Error calculando:', error);
      this.showStatus('Error de conexión', 'error');
      this.resultDisplay.textContent = 'Error';
    }
  }

  /**
     * Parsear expresión para convertirla en llamada a API
     */
  parseExpression(expression) {
    // Simplificado: buscar operación básica
    const operations = [
      { symbol: '÷', name: 'divide' },
      { symbol: '×', name: 'multiply' },
      { symbol: '+', name: 'add' },
      { symbol: '-', name: 'subtract' },
      { symbol: '%', name: 'percentage' },
    ];

    for (const op of operations) {
      if (expression.includes(op.symbol)) {
        const parts = expression.split(op.symbol).map(p => p.trim());
        if (parts.length === 2) {
          const a = parseFloat(parts[0]);
          const b = parseFloat(parts[1]);

          if (!isNaN(a) && !isNaN(b)) {
            return {
              operation: op.name,
              a: a,
              b: b,
            };
          }
        }
      }
    }

    return null;
  }

  /**
     * Calcular funciones especiales (sqrt, power)
     */
  async calculateFunction(func) {
    if (!this.currentExpression && this.lastResult === null) {
      this.showStatus('Ingresa un número primero', 'warning');
      return;
    }

    const number = parseFloat(this.currentExpression) || this.lastResult;

    if (isNaN(number)) {
      this.showStatus('Número inválido', 'error');
      return;
    }

    try {
      let calculation = null;

      if (func === 'sqrt') {
        calculation = {
          operation: 'square_root',
          a: number,
        };
      } else if (func === 'power') {
        calculation = {
          operation: 'power',
          a: number,
          b: 2,
        };
      }

      if (calculation) {
        const response = await fetch('/api/calculate', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(calculation),
        });

        const data = await response.json();

        if (response.ok) {
          this.lastResult = data.result;
          this.currentExpression = data.result.toString();
          this.resultDisplay.textContent = '= ' + data.result;
          this.updateDisplay();

          // Agregar al historial
          const funcName = func === 'sqrt' ? '√' : '²';
          this.addToHistory({
            expression: funcName + '(' + number + ')',
            result: data.result,
            timestamp: data.timestamp,
          });

          this.showStatus(`${funcName} calculado`, 'success');
        } else {
          this.showStatus(data.error || 'Error en el cálculo', 'error');
        }
      }

    } catch (error) {
      console.error('Error calculando función:', error);
      this.showStatus('Error de conexión', 'error');
    }
  }

  /**
     * Agregar entrada al historial
     */
  addToHistory(entry) {
    this.history.unshift(entry);

    // Mantener solo las últimas 20 entradas
    if (this.history.length > 20) {
      this.history = this.history.slice(0, 20);
    }

    this.updateHistoryDisplay();
  }

  /**
     * Cargar historial desde la API
     */
  async loadHistory() {
    try {
      const response = await fetch('/api/history');
      const data = await response.json();

      if (response.ok) {
        this.history = data.history || [];
        this.updateHistoryDisplay();
      }
    } catch (error) {
      console.warn('No se pudo cargar el historial:', error);
    }
  }

  /**
     * Actualizar display del historial
     */
  updateHistoryDisplay() {
    const historyContainer = document.getElementById('history-container');
    if (!historyContainer) return;

    historyContainer.innerHTML = '';

    if (this.history.length === 0) {
      historyContainer.innerHTML = '<p class="text-muted">Sin historial</p>';
      return;
    }

    this.history.forEach((entry) => {
      const historyItem = document.createElement('div');
      historyItem.className = 'history-item d-flex justify-content-between align-items-center';

      historyItem.innerHTML = `
                <div>
                    <div class="expression">${entry.expression || 'N/A'}</div>
                    <small class="text-muted">${this.formatTimestamp(entry.timestamp)}</small>
                </div>
                <div class="result">
                    <strong>${entry.result}</strong>
                </div>
            `;

      // Hacer clic para usar resultado
      historyItem.addEventListener('click', () => {
        this.currentExpression = entry.result.toString();
        this.lastResult = entry.result;
        this.updateDisplay();
        this.showStatus('Resultado cargado', 'info');
      });

      historyContainer.appendChild(historyItem);
    });
  }

  /**
     * Limpiar historial
     */
  async clearHistory() {
    try {
      const response = await fetch('/api/history', {
        method: 'DELETE',
      });

      if (response.ok) {
        this.history = [];
        this.updateHistoryDisplay();
        this.showStatus('Historial limpio', 'success');
      } else {
        this.showStatus('Error limpiando historial', 'error');
      }
    } catch (error) {
      console.error('Error limpiando historial:', error);
      this.showStatus('Error de conexión', 'error');
    }
  }

  /**
     * Mostrar mensaje de estado
     */
  showStatus(message, type = 'info') {
    // Crear o actualizar toast de notificación
    const toastContainer = document.getElementById('toast-container') || this.createToastContainer();

    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${this.getBootstrapColor(type)} border-0`;
    toast.setAttribute('role', 'alert');

    toast.innerHTML = `
            <div class="d-flex">
                <div class="toast-body">
                    <i class="fas ${this.getStatusIcon(type)} me-2"></i>
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        `;

    toastContainer.appendChild(toast);

    // Activar toast
    const bsToast = new bootstrap.Toast(toast, {
      autohide: true,
      delay: 3000,
    });
    bsToast.show();

    // Limpiar después de que se oculte
    toast.addEventListener('hidden.bs.toast', () => {
      toast.remove();
    });
  }

  createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'toast-container position-fixed top-0 end-0 p-3';
    document.body.appendChild(container);
    return container;
  }

  getBootstrapColor(type) {
    const colors = {
      success: 'success',
      error: 'danger',
      warning: 'warning',
      info: 'info',
    };
    return colors[type] || 'info';
  }

  getStatusIcon(type) {
    const icons = {
      success: 'fa-check-circle',
      error: 'fa-exclamation-triangle',
      warning: 'fa-exclamation-circle',
      info: 'fa-info-circle',
    };
    return icons[type] || 'fa-info-circle';
  }

  formatTimestamp(timestamp) {
    if (!timestamp) return 'Hace un momento';

    try {
      const date = new Date(timestamp);
      const now = new Date();
      const diffMs = now - date;
      const diffMins = Math.floor(diffMs / (1000 * 60));

      if (diffMins < 1) return 'Hace un momento';
      if (diffMins < 60) return `Hace ${diffMins} min`;
      if (diffMins < 1440) return `Hace ${Math.floor(diffMins / 60)} h`;

      return date.toLocaleDateString();
    } catch (error) {
      return 'Hace un momento';
    }
  }
}

// Funciones globales para los botones HTML

let calculatorApp;

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', () => {
  calculatorApp = new CalculatorApp();
});

// Funciones globales para compatibilidad con HTML (llamadas desde onclick).
// Se asignan a `window` para que ESLint las reconozca como usadas y para
// dejar explicita la intencion de exponerlas globalmente.
window.addToExpression = function addToExpression(value) {
  calculatorApp?.addToExpression(value);
};

window.calculateResult = function calculateResult() {
  calculatorApp?.calculateResult();
};

window.clearCalculator = function clearCalculator() {
  calculatorApp?.clearCalculator();
};

window.backspace = function backspace() {
  calculatorApp?.backspace();
};

window.toggleSign = function toggleSign() {
  calculatorApp?.toggleSign();
};

window.calculateFunction = function calculateFunction(func) {
  calculatorApp?.calculateFunction(func);
};

window.clearHistory = function clearHistory() {
  calculatorApp?.clearHistory();
};

// Exportar para módulos ES6 si es necesario
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { CalculatorApp };
}
