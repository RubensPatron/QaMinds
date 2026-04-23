"""
Step definitions para la Feature Calculadora - Módulo 4
======================================================

Implementa los steps para testing de calculadora básica con BDD.
"""

import operator

from behave import given, then, when


class Calculadora:
    """Clase simulada de calculadora para testing"""

    def __init__(self):
        self.resultado = 0
        self.error = None
        self.historial = []

    def sumar(self, a, b):
        """Suma dos números"""
        try:
            resultado = float(a) + float(b)
            self.resultado = resultado
            self.error = None
            self.historial.append(f"{a} + {b} = {resultado}")
            return resultado
        except (ValueError, TypeError) as e:
            self.error = f"Error en suma: {e}"
            return None

    def restar(self, a, b):
        """Resta dos números"""
        try:
            resultado = float(a) - float(b)
            self.resultado = resultado
            self.error = None
            self.historial.append(f"{a} - {b} = {resultado}")
            return resultado
        except (ValueError, TypeError) as e:
            self.error = f"Error en resta: {e}"
            return None

    def multiplicar(self, a, b):
        """Multiplica dos números"""
        try:
            resultado = float(a) * float(b)
            self.resultado = resultado
            self.error = None
            self.historial.append(f"{a} * {b} = {resultado}")
            return resultado
        except (ValueError, TypeError) as e:
            self.error = f"Error en multiplicación: {e}"
            return None

    def dividir(self, a, b):
        """Divide dos números"""
        try:
            if float(b) == 0:
                self.error = "No se puede dividir por cero"
                return None

            resultado = float(a) / float(b)
            self.resultado = resultado
            self.error = None
            self.historial.append(f"{a} / {b} = {resultado}")
            return resultado
        except (ValueError, TypeError) as e:
            self.error = f"Error en división: {e}"
            return None

    def reset(self):
        """Reinicia la calculadora"""
        self.resultado = 0
        self.error = None
        self.historial = []


# Step definitions


@given("que tengo una calculadora")
def step_tengo_calculadora(context):
    """Inicializa una calculadora en el contexto"""
    context.calculadora = Calculadora()
    assert context.calculadora is not None


@when("sumo {numero1:d} y {numero2:d}")
def step_sumo_numeros(context, numero1, numero2):
    """Realiza suma de dos números enteros"""
    context.resultado_operacion = context.calculadora.sumar(numero1, numero2)


@when("resto {numero1:d} menos {numero2:d}")
def step_resto_numeros(context, numero1, numero2):
    """Realiza resta de dos números enteros"""
    context.resultado_operacion = context.calculadora.restar(numero1, numero2)


@when("multiplico {numero1:d} y {numero2:d}")
def step_multiplico_numeros(context, numero1, numero2):
    """Realiza multiplicación de dos números enteros"""
    context.resultado_operacion = context.calculadora.multiplicar(numero1, numero2)


@when("divido {numero1:d} entre {numero2:d}")
def step_divido_numeros(context, numero1, numero2):
    """Realiza división de dos números enteros"""
    context.resultado_operacion = context.calculadora.dividir(numero1, numero2)


@when("sumo {numero1} y {numero2}")
def step_sumo_numeros_genericos(context, numero1, numero2):
    """Realiza suma de dos números (acepta decimales y negativos)"""
    context.resultado_operacion = context.calculadora.sumar(numero1, numero2)


@when("multiplico {numero1} y {numero2}")
def step_multiplico_numeros_genericos(context, numero1, numero2):
    """Realiza multiplicación de dos números (acepta decimales y negativos)"""
    context.resultado_operacion = context.calculadora.multiplicar(numero1, numero2)


@then("el resultado debería ser {resultado_esperado:d}")
def step_resultado_entero(context, resultado_esperado):
    """Verifica que el resultado sea el número entero esperado"""
    assert (
        context.resultado_operacion is not None
    ), "No se obtuvo resultado de la operación"
    assert (
        context.resultado_operacion == resultado_esperado
    ), f"Esperado: {resultado_esperado}, Obtenido: {context.resultado_operacion}"

    # Verificar también en la calculadora
    assert (
        context.calculadora.resultado == resultado_esperado
    ), f"Resultado en calculadora inconsistente: {context.calculadora.resultado}"


@then("el resultado debería ser {resultado_esperado}")
def step_resultado_generico(context, resultado_esperado):
    """Verifica que el resultado sea el valor esperado (acepta decimales)"""
    assert (
        context.resultado_operacion is not None
    ), "No se obtuvo resultado de la operación"

    # Convertir resultado esperado a float para comparación
    resultado_float = float(resultado_esperado)

    # Permitir pequeña diferencia por precisión de flotantes
    diferencia = abs(context.resultado_operacion - resultado_float)
    assert (
        diferencia < 0.0001
    ), f"Esperado: {resultado_esperado}, Obtenido: {context.resultado_operacion}, Diferencia: {diferencia}"


@then("debería obtener un error")
def step_deberia_obtener_error(context):
    """Verifica que se haya producido un error"""
    assert (
        context.resultado_operacion is None
    ), f"Se esperaba un error pero se obtuvo resultado: {context.resultado_operacion}"
    assert (
        context.calculadora.error is not None
    ), "No se registró ningún error en la calculadora"


@then('el mensaje debería ser "{mensaje_esperado}"')
def step_mensaje_error(context, mensaje_esperado):
    """Verifica que el mensaje de error sea el esperado"""
    assert context.calculadora.error is not None, "No hay mensaje de error"
    assert (
        context.calculadora.error == mensaje_esperado
    ), f"Mensaje esperado: '{mensaje_esperado}', Obtenido: '{context.calculadora.error}'"


# Steps adicionales para debugging y verificación


@then("la calculadora debería tener un historial")
def step_tiene_historial(context):
    """Verifica que la calculadora mantenga historial"""
    assert (
        len(context.calculadora.historial) > 0
    ), "La calculadora no tiene historial de operaciones"


@then('el historial debería contener "{operacion}"')
def step_historial_contiene(context, operacion):
    """Verifica que el historial contenga una operación específica"""
    assert (
        operacion in context.calculadora.historial
    ), f"El historial {context.calculadora.historial} no contiene '{operacion}'"


@given("que la calculadora está limpia")
def step_calculadora_limpia(context):
    """Asegura que la calculadora esté en estado limpio"""
    if hasattr(context, "calculadora"):
        context.calculadora.reset()
    else:
        context.calculadora = Calculadora()


@when("realizo operaciones múltiples")
def step_operaciones_multiples(context):
    """Realiza múltiples operaciones según una tabla"""
    if not hasattr(context, "resultados_multiples"):
        context.resultados_multiples = []

    # Este step se usa típicamente con tablas en los scenarios
    for row in context.table:
        operacion = row["operacion"]
        num1 = float(row["numero1"])
        num2 = float(row["numero2"])

        if operacion == "sumo":
            resultado = context.calculadora.sumar(num1, num2)
        elif operacion == "multiplico":
            resultado = context.calculadora.multiplicar(num1, num2)
        elif operacion == "resto":
            resultado = context.calculadora.restar(num1, num2)
        elif operacion == "divido":
            resultado = context.calculadora.dividir(num1, num2)
        else:
            resultado = None

        context.resultados_multiples.append(
            {
                "operacion": f"{operacion} {num1} y {num2}",
                "resultado": resultado,
                "esperado": float(row["resultado"]) if row.get("resultado") else None,
            }
        )


@then("todos los resultados deberían ser correctos")
def step_todos_resultados_correctos(context):
    """Verifica que todos los resultados de operaciones múltiples sean correctos"""
    assert hasattr(
        context, "resultados_multiples"
    ), "No se encontraron resultados de operaciones múltiples"

    for item in context.resultados_multiples:
        if item["esperado"] is not None:
            assert (
                item["resultado"] is not None
            ), f"Error en {item['operacion']}: resultado es None"

            diferencia = abs(item["resultado"] - item["esperado"])
            assert (
                diferencia < 0.0001
            ), f"Error en {item['operacion']}: esperado {item['esperado']}, obtenido {item['resultado']}"


# Debug steps para troubleshooting


@then("muestro el estado de la calculadora")
def step_mostrar_estado_calculadora(context):
    """Step de debug para mostrar el estado completo de la calculadora"""
    print(f"\n🔍 Estado de la calculadora:")
    print(f"  • Resultado actual: {context.calculadora.resultado}")
    print(f"  • Error: {context.calculadora.error}")
    print(f"  • Historial: {context.calculadora.historial}")

    if hasattr(context, "resultado_operacion"):
        print(f"  • Último resultado de operación: {context.resultado_operacion}")


@then("verifico la precisión matemática")
def step_verificar_precision(context):
    """Verifica que los cálculos mantengan precisión adecuada"""
    # Realizar operación conocida que puede tener problemas de precisión
    resultado = context.calculadora.dividir(1, 3)
    producto = context.calculadora.multiplicar(resultado, 3)

    # Debería estar muy cerca de 1
    diferencia = abs(producto - 1.0)
    assert (
        diferencia < 0.00001
    ), f"Problema de precisión: 1/3*3 = {producto}, diferencia con 1.0 = {diferencia}"

    print(f"✅ Precisión verificada: 1/3*3 = {producto} (diferencia: {diferencia})")
