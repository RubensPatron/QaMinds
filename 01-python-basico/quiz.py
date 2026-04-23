"""
Ejercicio 5: Quiz Interactivo de Python
=======================================

Sistema de evaluación interactivo que prueba el conocimiento
de los conceptos fundamentales de Python aprendidos en el módulo.

Objetivos:
- Evaluación de conocimientos de Python
- Sistema de preguntas aleatorias
- Múltiples tipos de pregunta
- Sistema de puntuación
- Análisis de resultados
- Guardado de historial
"""

import datetime
import json
import random
import re
import time
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional, Tuple, Union


class TipoPregunta(Enum):
    """Tipos de pregunta disponibles"""

    MULTIPLE_CHOICE = "multiple_choice"
    VERDADERO_FALSO = "verdadero_falso"
    CODIGO_COMPLETION = "codigo_completion"
    CODIGO_OUTPUT = "codigo_output"
    DEFINICION = "definicion"


class DificultadPregunta(Enum):
    """Niveles de dificultad"""

    BASICO = "basico"
    INTERMEDIO = "intermedio"
    AVANZADO = "avanzado"


@dataclass
class Pregunta:
    """Representa una pregunta del quiz"""

    id: str
    tipo: TipoPregunta
    dificultad: DificultadPregunta
    tema: str
    enunciado: str
    opciones: List[str] = None  # Para múltiple choice
    respuesta_correcta: Union[str, int] = None
    explicacion: str = ""
    puntos: int = 1
    codigo_ejemplo: str = ""

    def es_respuesta_correcta(self, respuesta_usuario: str) -> bool:
        """Verifica si la respuesta del usuario es correcta"""
        if self.tipo == TipoPregunta.MULTIPLE_CHOICE:
            try:
                opcion_usuario = int(respuesta_usuario) - 1
                return opcion_usuario == self.respuesta_correcta
            except (ValueError, IndexError):
                return False

        elif self.tipo == TipoPregunta.VERDADERO_FALSO:
            respuesta_norm = respuesta_usuario.lower().strip()
            respuesta_correcta_norm = str(self.respuesta_correcta).lower()
            return respuesta_norm in [
                respuesta_correcta_norm,
                "v" if respuesta_correcta_norm == "verdadero" else "f",
                "true" if respuesta_correcta_norm == "verdadero" else "false",
            ]

        elif self.tipo in [TipoPregunta.CODIGO_COMPLETION, TipoPregunta.DEFINICION]:
            # Comparación flexible para código y definiciones
            respuesta_limpia = self._limpiar_respuesta(respuesta_usuario)
            correcta_limpia = self._limpiar_respuesta(str(self.respuesta_correcta))
            return respuesta_limpia == correcta_limpia

        elif self.tipo == TipoPregunta.CODIGO_OUTPUT:
            # Comparación exacta para outputs de código
            return respuesta_usuario.strip() == str(self.respuesta_correcta).strip()

        return False

    def _limpiar_respuesta(self, respuesta: str) -> str:
        """Limpia la respuesta para comparación flexible"""
        # Eliminar espacios extras, convertir a minúsculas, etc.
        limpia = re.sub(r"\s+", " ", respuesta.strip().lower())
        # Eliminar caracteres especiales comunes
        limpia = re.sub(r"[^\w\s]", "", limpia)
        return limpia

    def mostrar(self, numero: int):
        """Muestra la pregunta formateada"""
        dificultad_emoji = {
            DificultadPregunta.BASICO: "🟢",
            DificultadPregunta.INTERMEDIO: "🟡",
            DificultadPregunta.AVANZADO: "🔴",
        }

        tipo_emoji = {
            TipoPregunta.MULTIPLE_CHOICE: "🔤",
            TipoPregunta.VERDADERO_FALSO: "✅❌",
            TipoPregunta.CODIGO_COMPLETION: "💻",
            TipoPregunta.CODIGO_OUTPUT: "📤",
            TipoPregunta.DEFINICION: "📖",
        }

        print(f"\n{'='*80}")
        print(
            f"❓ PREGUNTA {numero} {dificultad_emoji[self.dificultad]} {tipo_emoji[self.tipo]}"
        )
        print(f"📚 Tema: {self.tema} | Puntos: {self.puntos}")
        print(f"{'='*80}")

        print(f"\n{self.enunciado}")

        if self.codigo_ejemplo:
            print(f"\n💻 Código:")
            print("-" * 40)
            print(self.codigo_ejemplo)
            print("-" * 40)

        if self.tipo == TipoPregunta.MULTIPLE_CHOICE and self.opciones:
            print("\n🎯 Opciones:")
            for i, opcion in enumerate(self.opciones, 1):
                print(f"  {i}. {opcion}")
            print("\n💡 Responde con el número de la opción (1, 2, 3...)")

        elif self.tipo == TipoPregunta.VERDADERO_FALSO:
            print("\n💡 Responde: V (Verdadero) o F (Falso)")

        elif self.tipo == TipoPregunta.CODIGO_COMPLETION:
            print("\n💡 Completa el código faltante")

        elif self.tipo == TipoPregunta.CODIGO_OUTPUT:
            print("\n💡 ¿Cuál será la salida de este código?")

        elif self.tipo == TipoPregunta.DEFINICION:
            print("\n💡 Proporciona la definición o explicación")


@dataclass
class ResultadoQuiz:
    """Resultado de un quiz completado"""

    fecha: datetime.datetime
    puntuacion_total: int
    puntuacion_maxima: int
    tiempo_total: float  # en segundos
    preguntas_correctas: int
    preguntas_totales: int
    temas_evaluados: List[str]
    nivel_dificultad: str
    detalles_respuestas: List[Dict]

    @property
    def porcentaje(self) -> float:
        """Porcentaje de aciertos"""
        if self.puntuacion_maxima == 0:
            return 0.0
        return (self.puntuacion_total / self.puntuacion_maxima) * 100

    @property
    def calificacion_letra(self) -> str:
        """Calificación en letra basada en el porcentaje"""
        porcentaje = self.porcentaje

        if porcentaje >= 95:
            return "A+"
        elif porcentaje >= 90:
            return "A"
        elif porcentaje >= 85:
            return "A-"
        elif porcentaje >= 80:
            return "B+"
        elif porcentaje >= 75:
            return "B"
        elif porcentaje >= 70:
            return "B-"
        elif porcentaje >= 65:
            return "C+"
        elif porcentaje >= 60:
            return "C"
        elif porcentaje >= 55:
            return "C-"
        else:
            return "F"

    def mostrar_resumen(self):
        """Muestra un resumen del resultado"""
        print(f"\n{'='*80}")
        print(f"📊 RESULTADO DEL QUIZ")
        print(f"{'='*80}")

        print(f"📅 Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"⏱️  Tiempo total: {self.tiempo_total:.1f} segundos")
        print(
            f"🎯 Puntuación: {self.puntuacion_total}/{self.puntuacion_maxima} ({self.porcentaje:.1f}%)"
        )
        print(f"📈 Calificación: {self.calificacion_letra}")
        print(
            f"✅ Respuestas correctas: {self.preguntas_correctas}/{self.preguntas_totales}"
        )

        # Análisis por tema
        if self.detalles_respuestas:
            temas_rendimiento = {}
            for detalle in self.detalles_respuestas:
                tema = detalle["tema"]
                if tema not in temas_rendimiento:
                    temas_rendimiento[tema] = {"correctas": 0, "total": 0}

                temas_rendimiento[tema]["total"] += 1
                if detalle["correcta"]:
                    temas_rendimiento[tema]["correctas"] += 1

            print(f"\n📚 Rendimiento por tema:")
            for tema, stats in temas_rendimiento.items():
                porcentaje_tema = (stats["correctas"] / stats["total"]) * 100
                print(
                    f"  • {tema}: {stats['correctas']}/{stats['total']} ({porcentaje_tema:.1f}%)"
                )

        # Comentario motivacional
        if self.porcentaje >= 90:
            print(f"\n🎉 ¡Excelente trabajo! Dominas muy bien los conceptos.")
        elif self.porcentaje >= 75:
            print(f"\n👍 ¡Buen trabajo! Tienes una base sólida.")
        elif self.porcentaje >= 60:
            print(f"\n📚 Buen esfuerzo. Revisa los temas con más dificultades.")
        else:
            print(f"\n💪 Sigue practicando. La programación mejora con la práctica.")

        print(f"\n{'='*80}")


class BancoPreguntasPython:
    """Banco de preguntas sobre Python básico"""

    def __init__(self):
        self.preguntas = self._crear_preguntas()

    def _crear_preguntas(self) -> List[Pregunta]:
        """Crea el banco completo de preguntas"""
        preguntas = []

        # Preguntas sobre variables y tipos de datos
        preguntas.extend(
            [
                Pregunta(
                    id="var_001",
                    tipo=TipoPregunta.MULTIPLE_CHOICE,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Variables y Tipos",
                    enunciado="¿Cuál de las siguientes es una forma INCORRECTA de declarar una variable en Python?",
                    opciones=[
                        "nombre = 'Juan'",
                        "2edad = 25",
                        "_edad = 25",
                        "edad_usuario = 25",
                    ],
                    respuesta_correcta=1,  # 2edad = 25
                    explicacion="Los nombres de variables no pueden empezar con un número.",
                    puntos=1,
                ),
                Pregunta(
                    id="var_002",
                    tipo=TipoPregunta.CODIGO_OUTPUT,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Variables y Tipos",
                    enunciado="¿Qué imprimirá el siguiente código?",
                    codigo_ejemplo="x = 5\ny = '5'\nprint(x + int(y))",
                    respuesta_correcta="10",
                    explicacion="x es 5 (entero), y se convierte a entero con int(y), resultado: 5 + 5 = 10",
                    puntos=2,
                ),
                Pregunta(
                    id="var_003",
                    tipo=TipoPregunta.VERDADERO_FALSO,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Variables y Tipos",
                    enunciado="En Python, las variables son tipadas dinámicamente (pueden cambiar de tipo durante la ejecución).",
                    respuesta_correcta="verdadero",
                    explicacion="Python es dinámicamente tipado, las variables pueden cambiar de tipo.",
                    puntos=1,
                ),
            ]
        )

        # Preguntas sobre estructuras de datos
        preguntas.extend(
            [
                Pregunta(
                    id="list_001",
                    tipo=TipoPregunta.MULTIPLE_CHOICE,
                    dificultad=DificultadPregunta.INTERMEDIO,
                    tema="Listas",
                    enunciado="¿Cuál es la diferencia entre lista.append() y lista.extend()?",
                    opciones=[
                        "No hay diferencia, son sinónimos",
                        "append() agrega un elemento, extend() agrega múltiples elementos",
                        "extend() es más rápido que append()",
                        "append() solo funciona con números",
                    ],
                    respuesta_correcta=1,  # append() agrega un elemento, extend() agrega múltiples
                    explicacion="append() agrega UN elemento al final, extend() agrega CADA elemento de un iterable.",
                    puntos=2,
                ),
                Pregunta(
                    id="list_002",
                    tipo=TipoPregunta.CODIGO_OUTPUT,
                    dificultad=DificultadPregunta.INTERMEDIO,
                    tema="Listas",
                    enunciado="¿Qué imprimirá este código?",
                    codigo_ejemplo="lista = [1, 2, 3]\nlista.append([4, 5])\nprint(len(lista))",
                    respuesta_correcta="4",
                    explicacion="append() agrega [4, 5] como UN elemento, la lista queda [1, 2, 3, [4, 5]]",
                    puntos=2,
                ),
                Pregunta(
                    id="dict_001",
                    tipo=TipoPregunta.CODIGO_COMPLETION,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Diccionarios",
                    enunciado="¿Qué método usarías para obtener un valor de un diccionario con un valor por defecto si la clave no existe?",
                    respuesta_correcta="get",
                    explicacion="dict.get(clave, default) devuelve el valor o el default si la clave no existe.",
                    puntos=1,
                ),
            ]
        )

        # Preguntas sobre funciones
        preguntas.extend(
            [
                Pregunta(
                    id="func_001",
                    tipo=TipoPregunta.MULTIPLE_CHOICE,
                    dificultad=DificultadPregunta.INTERMEDIO,
                    tema="Funciones",
                    enunciado="¿Cuál es la diferencia entre *args y **kwargs en una función?",
                    opciones=[
                        "*args para argumentos posicionales variables, **kwargs para argumentos con nombre variables",
                        "*args para argumentos opcionales, **kwargs para argumentos obligatorios",
                        "No hay diferencia, son sinónimos",
                        "*args para números, **kwargs para strings",
                    ],
                    respuesta_correcta=0,  # Primera opción correcta
                    explicacion="*args captura argumentos posicionales extras, **kwargs captura argumentos con nombre (keyword) extras.",
                    puntos=2,
                ),
                Pregunta(
                    id="func_002",
                    tipo=TipoPregunta.CODIGO_OUTPUT,
                    dificultad=DificultadPregunta.AVANZADO,
                    tema="Funciones",
                    enunciado="¿Qué imprimirá este código?",
                    codigo_ejemplo="""def modificar_lista(lista=[]):
    lista.append(1)
    return lista

print(len(modificar_lista()))
print(len(modificar_lista()))""",
                    respuesta_correcta="1\n2",
                    explicacion="Lista mutable como default argument causa que se reutilice la misma lista entre llamadas.",
                    puntos=3,
                ),
            ]
        )

        # Preguntas sobre POO
        preguntas.extend(
            [
                Pregunta(
                    id="oop_001",
                    tipo=TipoPregunta.DEFINICION,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Programación Orientada a Objetos",
                    enunciado="¿Qué es el método __init__ en una clase de Python?",
                    respuesta_correcta="constructor",
                    explicacion="__init__ es el constructor de la clase, se ejecuta automáticamente al crear un objeto.",
                    puntos=2,
                ),
                Pregunta(
                    id="oop_002",
                    tipo=TipoPregunta.MULTIPLE_CHOICE,
                    dificultad=DificultadPregunta.INTERMEDIO,
                    tema="Programación Orientada a Objetos",
                    enunciado="¿Cuál es el propósito del parámetro 'self' en los métodos de clase?",
                    opciones=[
                        "Es una palabra clave reservada obligatoria",
                        "Hace referencia a la instancia actual del objeto",
                        "Es el nombre de la clase",
                        "Indica que el método es público",
                    ],
                    respuesta_correcta=1,  # Referencia a la instancia actual
                    explicacion="'self' es una referencia a la instancia actual del objeto, permitiendo acceso a sus atributos y métodos.",
                    puntos=2,
                ),
            ]
        )

        # Preguntas sobre manejo de errores
        preguntas.extend(
            [
                Pregunta(
                    id="err_001",
                    tipo=TipoPregunta.MULTIPLE_CHOICE,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Manejo de Errores",
                    enunciado="¿Cuál es la estructura correcta para manejar excepciones en Python?",
                    opciones=[
                        "try-catch-finally",
                        "try-except-finally",
                        "catch-try-finally",
                        "begin-rescue-end",
                    ],
                    respuesta_correcta=1,  # try-except-finally
                    explicacion="Python usa try-except-finally para el manejo de excepciones.",
                    puntos=1,
                ),
                Pregunta(
                    id="err_002",
                    tipo=TipoPregunta.VERDADERO_FALSO,
                    dificultad=DificultadPregunta.INTERMEDIO,
                    tema="Manejo de Errores",
                    enunciado="El bloque 'finally' siempre se ejecuta, incluso si hay un 'return' en el bloque 'try'.",
                    respuesta_correcta="verdadero",
                    explicacion="El bloque finally SIEMPRE se ejecuta, sin importar cómo salga del try-except.",
                    puntos=2,
                ),
            ]
        )

        # Preguntas sobre archivos
        preguntas.extend(
            [
                Pregunta(
                    id="file_001",
                    tipo=TipoPregunta.CODIGO_COMPLETION,
                    dificultad=DificultadPregunta.BASICO,
                    tema="Manejo de Archivos",
                    enunciado="¿Qué modo de apertura usarías para leer un archivo de texto?",
                    respuesta_correcta="r",
                    explicacion="'r' (read) es el modo para leer archivos de texto.",
                    puntos=1,
                ),
                Pregunta(
                    id="file_002",
                    tipo=TipoPregunta.MULTIPLE_CHOICE,
                    dificultad=DificultadPregunta.INTERMEDIO,
                    tema="Manejo de Archivos",
                    enunciado="¿Cuál es la ventaja de usar 'with open()' para manejar archivos?",
                    opciones=[
                        "Es más rápido que open() normal",
                        "Automáticamente cierra el archivo, incluso si hay errores",
                        "Permite leer archivos más grandes",
                        "Funciona solo con archivos de texto",
                    ],
                    respuesta_correcta=1,  # Cierra automáticamente
                    explicacion="'with' es un context manager que garantiza que el archivo se cierre automáticamente.",
                    puntos=2,
                ),
            ]
        )

        return preguntas

    def obtener_preguntas_por_tema(self, tema: str) -> List[Pregunta]:
        """Obtiene preguntas filtradas por tema"""
        return [p for p in self.preguntas if p.tema.lower() == tema.lower()]

    def obtener_preguntas_por_dificultad(
        self, dificultad: DificultadPregunta
    ) -> List[Pregunta]:
        """Obtiene preguntas filtradas por dificultad"""
        return [p for p in self.preguntas if p.dificultad == dificultad]

    def obtener_temas_disponibles(self) -> List[str]:
        """Obtiene lista de temas únicos"""
        return list(set(p.tema for p in self.preguntas))


class QuizPython:
    """Sistema principal del quiz de Python"""

    def __init__(self, archivo_historial: str = "historial_quiz.json"):
        self.banco_preguntas = BancoPreguntasPython()
        self.archivo_historial = archivo_historial
        self.historial_resultados = self._cargar_historial()

    def crear_quiz_personalizado(
        self,
        num_preguntas: int = 10,
        temas: List[str] = None,
        dificultad: DificultadPregunta = None,
    ) -> List[Pregunta]:
        """Crea un quiz personalizado según los parámetros"""
        preguntas_disponibles = self.banco_preguntas.preguntas.copy()

        # Filtrar por tema si se especifica
        if temas:
            preguntas_disponibles = [
                p for p in preguntas_disponibles if p.tema in temas
            ]

        # Filtrar por dificultad si se especifica
        if dificultad:
            preguntas_disponibles = [
                p for p in preguntas_disponibles if p.dificultad == dificultad
            ]

        # Seleccionar aleatoriamente
        if len(preguntas_disponibles) < num_preguntas:
            num_preguntas = len(preguntas_disponibles)
            print(
                f"⚠️ Solo {num_preguntas} preguntas disponibles con los filtros aplicados"
            )

        return random.sample(preguntas_disponibles, num_preguntas)

    def ejecutar_quiz(self, preguntas: List[Pregunta]) -> ResultadoQuiz:
        """Ejecuta un quiz interactivo"""
        print(f"\n🚀 ¡Comenzando quiz con {len(preguntas)} preguntas!")
        print("💡 Puedes escribir 'salir' en cualquier momento para abandonar")

        tiempo_inicio = time.time()
        puntuacion_total = 0
        puntuacion_maxima = sum(p.puntos for p in preguntas)
        preguntas_correctas = 0
        detalles_respuestas = []

        for i, pregunta in enumerate(preguntas, 1):
            pregunta.mostrar(i)

            while True:
                respuesta = input(f"\n🎯 Tu respuesta: ").strip()

                if respuesta.lower() in ["salir", "exit", "quit"]:
                    print("\n⚠️ Quiz abandonado por el usuario")
                    return None

                if respuesta:
                    break
                else:
                    print("⚠️ Por favor ingresa una respuesta")

            # Evaluar respuesta
            es_correcta = pregunta.es_respuesta_correcta(respuesta)

            if es_correcta:
                print("✅ ¡Correcto!")
                puntuacion_total += pregunta.puntos
                preguntas_correctas += 1
            else:
                print("❌ Incorrecto")

                # Mostrar respuesta correcta según tipo
                if pregunta.tipo == TipoPregunta.MULTIPLE_CHOICE:
                    print(
                        f"✅ Respuesta correcta: {pregunta.opciones[pregunta.respuesta_correcta]}"
                    )
                else:
                    print(f"✅ Respuesta correcta: {pregunta.respuesta_correcta}")

            # Mostrar explicación si existe
            if pregunta.explicacion:
                print(f"💡 {pregunta.explicacion}")

            # Guardar detalle
            detalles_respuestas.append(
                {
                    "pregunta_id": pregunta.id,
                    "tema": pregunta.tema,
                    "dificultad": pregunta.dificultad.value,
                    "respuesta_usuario": respuesta,
                    "respuesta_correcta": str(pregunta.respuesta_correcta),
                    "correcta": es_correcta,
                    "puntos_obtenidos": pregunta.puntos if es_correcta else 0,
                    "puntos_posibles": pregunta.puntos,
                }
            )

            # Pausa entre preguntas (excepto la última)
            if i < len(preguntas):
                input("\n📥 Presiona Enter para la siguiente pregunta...")

        tiempo_fin = time.time()
        tiempo_total = tiempo_fin - tiempo_inicio

        # Crear resultado
        resultado = ResultadoQuiz(
            fecha=datetime.datetime.now(),
            puntuacion_total=puntuacion_total,
            puntuacion_maxima=puntuacion_maxima,
            tiempo_total=tiempo_total,
            preguntas_correctas=preguntas_correctas,
            preguntas_totales=len(preguntas),
            temas_evaluados=list(set(p.tema for p in preguntas)),
            nivel_dificultad="Mixto",  # Podría calcularse basado en las preguntas
            detalles_respuestas=detalles_respuestas,
        )

        return resultado

    def guardar_resultado(self, resultado: ResultadoQuiz):
        """Guarda el resultado en el historial"""
        if resultado:
            self.historial_resultados.append(resultado)
            self._guardar_historial()
            print("💾 Resultado guardado en el historial")

    def mostrar_estadisticas_historial(self):
        """Muestra estadísticas del historial de quizzes"""
        if not self.historial_resultados:
            print("📊 No hay historial de quizzes")
            return

        print(f"\n📊 ESTADÍSTICAS DEL HISTORIAL")
        print(f"{'='*50}")
        print(f"📈 Total de quizzes: {len(self.historial_resultados)}")

        # Estadísticas básicas
        puntuaciones = [r.porcentaje for r in self.historial_resultados]
        promedio = sum(puntuaciones) / len(puntuaciones)
        mejor_resultado = max(self.historial_resultados, key=lambda x: x.porcentaje)

        print(f"📊 Promedio general: {promedio:.1f}%")
        print(
            f"🏆 Mejor resultado: {mejor_resultado.porcentaje:.1f}% ({mejor_resultado.calificacion_letra})"
        )
        print(f"📅 Fecha mejor resultado: {mejor_resultado.fecha.strftime('%Y-%m-%d')}")

        # Progreso reciente
        if len(self.historial_resultados) >= 2:
            ultimos_5 = self.historial_resultados[-5:]
            promedio_reciente = sum(r.porcentaje for r in ultimos_5) / len(ultimos_5)
            print(
                f"📈 Promedio últimos {len(ultimos_5)} quizzes: {promedio_reciente:.1f}%"
            )

        # Distribución de calificaciones
        calificaciones = {}
        for resultado in self.historial_resultados:
            letra = resultado.calificacion_letra
            calificaciones[letra] = calificaciones.get(letra, 0) + 1

        print(f"\n📋 Distribución de calificaciones:")
        for letra in sorted(calificaciones.keys()):
            print(f"  {letra}: {calificaciones[letra]} vez(es)")

    def _cargar_historial(self) -> List[ResultadoQuiz]:
        """Carga el historial desde archivo"""
        try:
            with open(self.archivo_historial, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

                historial = []
                for item in datos:
                    resultado = ResultadoQuiz(
                        fecha=datetime.datetime.fromisoformat(item["fecha"]),
                        puntuacion_total=item["puntuacion_total"],
                        puntuacion_maxima=item["puntuacion_maxima"],
                        tiempo_total=item["tiempo_total"],
                        preguntas_correctas=item["preguntas_correctas"],
                        preguntas_totales=item["preguntas_totales"],
                        temas_evaluados=item["temas_evaluados"],
                        nivel_dificultad=item["nivel_dificultad"],
                        detalles_respuestas=item["detalles_respuestas"],
                    )
                    historial.append(resultado)

                return historial

        except FileNotFoundError:
            return []
        except Exception as e:
            print(f"⚠️ Error cargando historial: {e}")
            return []

    def _guardar_historial(self):
        """Guarda el historial en archivo"""
        try:
            datos_serializables = []
            for resultado in self.historial_resultados:
                datos_serializables.append(
                    {
                        "fecha": resultado.fecha.isoformat(),
                        "puntuacion_total": resultado.puntuacion_total,
                        "puntuacion_maxima": resultado.puntuacion_maxima,
                        "tiempo_total": resultado.tiempo_total,
                        "preguntas_correctas": resultado.preguntas_correctas,
                        "preguntas_totales": resultado.preguntas_totales,
                        "temas_evaluados": resultado.temas_evaluados,
                        "nivel_dificultad": resultado.nivel_dificultad,
                        "detalles_respuestas": resultado.detalles_respuestas,
                    }
                )

            with open(self.archivo_historial, "w", encoding="utf-8") as archivo:
                json.dump(datos_serializables, archivo, indent=2, ensure_ascii=False)

        except Exception as e:
            print(f"❌ Error guardando historial: {e}")


def menu_principal():
    """Menú principal del sistema de quiz"""
    quiz_system = QuizPython()

    print("🧠 ¡Bienvenido al Quiz Interactivo de Python!")
    print("📚 Pon a prueba tus conocimientos de programación")

    while True:
        print(f"\n{'='*60}")
        print("🧠 QUIZ PYTHON - MENÚ PRINCIPAL")
        print(f"{'='*60}")

        print("🎯 REALIZAR QUIZ:")
        print("  1. Quiz rápido (5 preguntas aleatorias)")
        print("  2. Quiz completo (10 preguntas aleatorias)")
        print("  3. Quiz personalizado")

        print("\n📊 ESTADÍSTICAS:")
        print("  4. Ver estadísticas del historial")
        print("  5. Ver último resultado")

        print("\n📚 INFORMACIÓN:")
        print("  6. Ver temas disponibles")
        print("  7. Acerca del quiz")

        print("\n🚪 8. Salir")
        print(f"{'='*60}")

        try:
            opcion = input("🎯 Selecciona una opción (1-8): ").strip()

            if opcion == "1":
                # Quiz rápido
                print("\n⚡ QUIZ RÁPIDO (5 preguntas)")
                preguntas = quiz_system.crear_quiz_personalizado(5)

                resultado = quiz_system.ejecutar_quiz(preguntas)

                if resultado:
                    resultado.mostrar_resumen()
                    quiz_system.guardar_resultado(resultado)

            elif opcion == "2":
                # Quiz completo
                print("\n📚 QUIZ COMPLETO (10 preguntas)")
                preguntas = quiz_system.crear_quiz_personalizado(10)

                resultado = quiz_system.ejecutar_quiz(preguntas)

                if resultado:
                    resultado.mostrar_resumen()
                    quiz_system.guardar_resultado(resultado)

            elif opcion == "3":
                # Quiz personalizado
                print("\n⚙️ CONFIGURAR QUIZ PERSONALIZADO")
                print("-" * 40)

                # Número de preguntas
                while True:
                    try:
                        num_preguntas = int(input("Número de preguntas (1-20): "))
                        if 1 <= num_preguntas <= 20:
                            break
                        else:
                            print("⚠️ Debe ser entre 1 y 20")
                    except ValueError:
                        print("⚠️ Ingresa un número válido")

                # Filtro por tema (opcional)
                temas_disponibles = (
                    quiz_system.banco_preguntas.obtener_temas_disponibles()
                )
                print(f"\n📚 Temas disponibles:")
                for i, tema in enumerate(temas_disponibles, 1):
                    print(f"  {i}. {tema}")

                print("  0. Todos los temas")

                tema_seleccionado = input(
                    "Selecciona tema (número o Enter para todos): "
                ).strip()

                temas_filtro = None
                if tema_seleccionado and tema_seleccionado != "0":
                    try:
                        idx = int(tema_seleccionado) - 1
                        if 0 <= idx < len(temas_disponibles):
                            temas_filtro = [temas_disponibles[idx]]
                    except ValueError:
                        pass

                # Filtro por dificultad (opcional)
                print(f"\n🎚️ Nivel de dificultad:")
                print("  1. Básico 🟢")
                print("  2. Intermedio 🟡")
                print("  3. Avanzado 🔴")
                print("  0. Todos los niveles")

                dificultad_opcion = input(
                    "Selecciona dificultad (número o Enter para todos): "
                ).strip()

                dificultad_filtro = None
                if dificultad_opcion:
                    dificultades = {
                        "1": DificultadPregunta.BASICO,
                        "2": DificultadPregunta.INTERMEDIO,
                        "3": DificultadPregunta.AVANZADO,
                    }
                    dificultad_filtro = dificultades.get(dificultad_opcion)

                # Crear y ejecutar quiz
                preguntas = quiz_system.crear_quiz_personalizado(
                    num_preguntas=num_preguntas,
                    temas=temas_filtro,
                    dificultad=dificultad_filtro,
                )

                if preguntas:
                    resultado = quiz_system.ejecutar_quiz(preguntas)

                    if resultado:
                        resultado.mostrar_resumen()
                        quiz_system.guardar_resultado(resultado)
                else:
                    print("❌ No hay preguntas disponibles con esos filtros")

            elif opcion == "4":
                # Estadísticas del historial
                quiz_system.mostrar_estadisticas_historial()

            elif opcion == "5":
                # Ver último resultado
                if quiz_system.historial_resultados:
                    print("\n📊 ÚLTIMO RESULTADO")
                    quiz_system.historial_resultados[-1].mostrar_resumen()
                else:
                    print("📊 No hay resultados en el historial")

            elif opcion == "6":
                # Ver temas disponibles
                temas = quiz_system.banco_preguntas.obtener_temas_disponibles()

                print(f"\n📚 TEMAS DISPONIBLES ({len(temas)})")
                print("-" * 30)

                for tema in sorted(temas):
                    num_preguntas = len(
                        quiz_system.banco_preguntas.obtener_preguntas_por_tema(tema)
                    )
                    print(f"  📖 {tema} ({num_preguntas} preguntas)")

            elif opcion == "7":
                # Acerca del quiz
                total_preguntas = len(quiz_system.banco_preguntas.preguntas)

                print(f"\n📚 ACERCA DEL QUIZ DE PYTHON")
                print("=" * 40)
                print("Este quiz evalúa tus conocimientos fundamentales de Python.")
                print(f"📊 Total de preguntas disponibles: {total_preguntas}")

                # Distribución por dificultad
                for dificultad in DificultadPregunta:
                    count = len(
                        quiz_system.banco_preguntas.obtener_preguntas_por_dificultad(
                            dificultad
                        )
                    )
                    emoji = {"basico": "🟢", "intermedio": "🟡", "avanzado": "🔴"}[
                        dificultad.value
                    ]
                    print(
                        f"  {emoji} {dificultad.value.capitalize()}: {count} preguntas"
                    )

                print(f"\n📚 Temas cubiertos:")
                temas = quiz_system.banco_preguntas.obtener_temas_disponibles()
                for tema in sorted(temas):
                    print(f"  • {tema}")

                print(f"\n🎯 Tipos de pregunta:")
                print(f"  🔤 Múltiple opción")
                print(f"  ✅❌ Verdadero/Falso")
                print(f"  💻 Completar código")
                print(f"  📤 Predecir output")
                print(f"  📖 Definiciones")

            elif opcion == "8":
                # Salir
                print("\n🧠 ¡Gracias por usar el Quiz de Python!")
                print("📚 ¡Sigue practicando y mejorando tus habilidades!")
                break

            else:
                print("❌ Opción no válida. Selecciona una opción del 1 al 8")

        except KeyboardInterrupt:
            print("\n\n⚠️ Programa interrumpido")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

        # Pausa para leer resultados (excepto al salir)
        if opcion != "8":
            input("\n📥 Presiona Enter para continuar...")


if __name__ == "__main__":
    menu_principal()
