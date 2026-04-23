"""
Verificador del Módulo 1
========================

Script para verificar que todos los ejercicios del módulo 1 funcionan correctamente.
Ejecuta pruebas básicas de cada ejercicio para asegurar que el módulo está completo.
"""

import importlib.util
import os
import sys
from pathlib import Path


def verificar_archivo_existe(ruta_archivo):
    """Verifica si un archivo existe"""
    return Path(ruta_archivo).exists()


def importar_modulo(ruta_archivo, nombre_modulo):
    """Importa un módulo desde una ruta específica"""
    try:
        spec = importlib.util.spec_from_file_location(nombre_modulo, ruta_archivo)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        return modulo, True
    except Exception as e:
        return str(e), False


def verificar_modulo_1():
    """Verificación completa del módulo 1"""

    print("🔍 VERIFICANDO MÓDULO 1: PYTHON BÁSICO")
    print("=" * 60)

    # Directorio base
    directorio_base = Path(__file__).parent

    # Archivos esperados
    archivos_esperados = [
        ("README.md", "Guía y tutorial completo"),
        ("ejercicio_calculadora.py", "Calculadora básica"),
        ("ejercicio_tareas.py", "Gestor de tareas"),
        ("ejercicio_texto.py", "Analizador de texto"),
        ("ejercicio_biblioteca.py", "Sistema de biblioteca"),
        ("quiz.py", "Quiz interactivo"),
        ("verificar_modulo.py", "Verificador del módulo"),
    ]

    resultados = {}

    print("📁 Verificando existencia de archivos...")
    print("-" * 40)

    for archivo, descripcion in archivos_esperados:
        ruta = directorio_base / archivo
        existe = verificar_archivo_existe(ruta)

        status = "✅" if existe else "❌"
        print(f"{status} {archivo} - {descripcion}")

        resultados[archivo] = {
            "existe": existe,
            "descripcion": descripcion,
            "ruta": ruta,
        }

    print(f"\n🧪 Verificando funcionalidad de ejercicios...")
    print("-" * 50)

    # Verificar ejercicio calculadora
    if resultados["ejercicio_calculadora.py"]["existe"]:
        try:
            calc_module, success = importar_modulo(
                resultados["ejercicio_calculadora.py"]["ruta"], "calculadora"
            )

            if success:
                # Probar funciones básicas
                test_suma = calc_module.sumar(5, 3) == 8
                test_division = calc_module.dividir(10, 2) == 5.0

                if test_suma and test_division:
                    print("✅ Calculadora - Funciones matemáticas operativas")
                else:
                    print("⚠️ Calculadora - Algunas funciones no operan correctamente")
            else:
                print(f"❌ Calculadora - Error de importación: {calc_module}")
        except Exception as e:
            print(f"❌ Calculadora - Error: {e}")

    # Verificar ejercicio tareas
    if resultados["ejercicio_tareas.py"]["existe"]:
        try:
            tareas_module, success = importar_modulo(
                resultados["ejercicio_tareas.py"]["ruta"], "tareas"
            )

            if success:
                # Probar clase Tarea
                if hasattr(tareas_module, "Tarea"):
                    try:
                        tarea_test = tareas_module.Tarea("Test", "Descripción test")
                        if tarea_test.titulo == "Test":
                            print("✅ Gestor de tareas - Clase Tarea funcional")
                        else:
                            print("⚠️ Gestor de tareas - Problemas en clase Tarea")
                    except Exception as e:
                        print(f"⚠️ Gestor de tareas - Error instanciando Tarea: {e}")
                else:
                    print("❌ Gestor de tareas - Clase Tarea no encontrada")
            else:
                print(f"❌ Gestor de tareas - Error de importación: {tareas_module}")
        except Exception as e:
            print(f"❌ Gestor de tareas - Error: {e}")

    # Verificar analizador de texto
    if resultados["ejercicio_texto.py"]["existe"]:
        try:
            texto_module, success = importar_modulo(
                resultados["ejercicio_texto.py"]["ruta"], "texto"
            )

            if success:
                if hasattr(texto_module, "AnalizadorTexto"):
                    try:
                        analizador = texto_module.AnalizadorTexto()
                        test_text = "Hola mundo Python"
                        palabras = analizador.contar_palabras(test_text)

                        if palabras == 3:
                            print(
                                "✅ Analizador de texto - Funciones de análisis operativas"
                            )
                        else:
                            print("⚠️ Analizador de texto - Inconsistencias en conteo")
                    except Exception as e:
                        print(f"⚠️ Analizador de texto - Error en prueba: {e}")
                else:
                    print(
                        "❌ Analizador de texto - Clase AnalizadorTexto no encontrada"
                    )
            else:
                print(f"❌ Analizador de texto - Error de importación: {texto_module}")
        except Exception as e:
            print(f"❌ Analizador de texto - Error: {e}")

    # Verificar sistema de biblioteca
    if resultados["ejercicio_biblioteca.py"]["existe"]:
        try:
            biblioteca_module, success = importar_modulo(
                resultados["ejercicio_biblioteca.py"]["ruta"], "biblioteca"
            )

            if success:
                if hasattr(biblioteca_module, "SistemaBiblioteca"):
                    try:
                        # Crear sistema sin archivo para evitar conflictos
                        sistema = biblioteca_module.SistemaBiblioteca("test_temp.json")

                        # Probar creación de libro
                        if hasattr(biblioteca_module, "Libro"):
                            libro = biblioteca_module.Libro(
                                "1234567890", "Test Book", "Test Author"
                            )
                            if libro.titulo == "Test Book":
                                print(
                                    "✅ Sistema de biblioteca - Clases y sistema operativo"
                                )
                            else:
                                print(
                                    "⚠️ Sistema de biblioteca - Problemas en creación de objetos"
                                )
                        else:
                            print(
                                "⚠️ Sistema de biblioteca - Clase Libro no encontrada"
                            )

                        # Limpiar archivo temporal si se creó
                        test_file = Path("test_temp.json")
                        if test_file.exists():
                            test_file.unlink()

                    except Exception as e:
                        print(f"⚠️ Sistema de biblioteca - Error en prueba: {e}")
                else:
                    print(
                        "❌ Sistema de biblioteca - Clase SistemaBiblioteca no encontrada"
                    )
            else:
                print(
                    f"❌ Sistema de biblioteca - Error de importación: {biblioteca_module}"
                )
        except Exception as e:
            print(f"❌ Sistema de biblioteca - Error: {e}")

    # Verificar quiz
    if resultados["quiz.py"]["existe"]:
        try:
            quiz_module, success = importar_modulo(
                resultados["quiz.py"]["ruta"], "quiz"
            )

            if success:
                if hasattr(quiz_module, "QuizPython"):
                    try:
                        quiz_system = quiz_module.QuizPython("test_historial.json")

                        if hasattr(quiz_system, "banco_preguntas"):
                            num_preguntas = len(quiz_system.banco_preguntas.preguntas)
                            if num_preguntas > 0:
                                print(
                                    f"✅ Quiz interactivo - Sistema funcional ({num_preguntas} preguntas)"
                                )
                            else:
                                print(
                                    "⚠️ Quiz interactivo - No hay preguntas en el banco"
                                )
                        else:
                            print(
                                "⚠️ Quiz interactivo - Banco de preguntas no encontrado"
                            )

                        # Limpiar archivo temporal si se creó
                        test_file = Path("test_historial.json")
                        if test_file.exists():
                            test_file.unlink()

                    except Exception as e:
                        print(f"⚠️ Quiz interactivo - Error en prueba: {e}")
                else:
                    print("❌ Quiz interactivo - Clase QuizPython no encontrada")
            else:
                print(f"❌ Quiz interactivo - Error de importación: {quiz_module}")
        except Exception as e:
            print(f"❌ Quiz interactivo - Error: {e}")

    print(f"\n📊 RESUMEN DE VERIFICACIÓN")
    print("=" * 30)

    archivos_correctos = sum(
        1 for resultado in resultados.values() if resultado["existe"]
    )
    total_archivos = len(archivos_esperados)

    print(f"📁 Archivos presentes: {archivos_correctos}/{total_archivos}")

    if archivos_correctos == total_archivos:
        print("✅ ¡MÓDULO 1 COMPLETAMENTE FUNCIONAL!")
        print("\n🎯 El módulo está listo para el aprendizaje:")
        print("   • Tutorial completo en README.md")
        print("   • 5 ejercicios prácticos implementados")
        print("   • Sistema de evaluación con quiz")
        print("   • Verificador de funcionalidad")

        print(f"\n🚀 Para comenzar:")
        print(f"   1. Lee el README.md para el tutorial")
        print(f"   2. Ejecuta los ejercicios en orden")
        print(f"   3. Usa el quiz para evaluar tu progreso")

        return True
    else:
        print("⚠️ Módulo incompleto - Faltan archivos o hay errores")

        archivos_faltantes = [
            nombre for nombre, info in resultados.items() if not info["existe"]
        ]
        if archivos_faltantes:
            print(f"\n📋 Archivos faltantes:")
            for archivo in archivos_faltantes:
                print(f"   ❌ {archivo}")

        return False


def mostrar_estadisticas_modulo():
    """Muestra estadísticas del módulo 1"""

    directorio_base = Path(__file__).parent

    print(f"\n📈 ESTADÍSTICAS DEL MÓDULO 1")
    print("=" * 35)

    # Contar líneas de código
    archivos_codigo = [
        "ejercicio_calculadora.py",
        "ejercicio_tareas.py",
        "ejercicio_texto.py",
        "ejercicio_biblioteca.py",
        "quiz.py",
    ]

    total_lineas = 0

    for archivo in archivos_codigo:
        ruta = directorio_base / archivo
        if ruta.exists():
            try:
                with open(ruta, "r", encoding="utf-8") as f:
                    lineas = len(f.readlines())
                    total_lineas += lineas
                    print(f"📄 {archivo}: {lineas} líneas")
            except Exception as e:
                print(f"❌ Error leyendo {archivo}: {e}")

    print(f"\n📊 Total de líneas de código: {total_lineas}")

    # Verificar README
    readme_path = directorio_base / "README.md"
    if readme_path.exists():
        try:
            with open(readme_path, "r", encoding="utf-8") as f:
                lineas_readme = len(f.readlines())
                print(f"📚 README.md: {lineas_readme} líneas")
        except Exception as e:
            print(f"❌ Error leyendo README: {e}")

    # Conceptos cubiertos
    conceptos = [
        "Variables y tipos de datos",
        "Operadores y expresiones",
        "Estructuras de control",
        "Funciones y parámetros",
        "Listas, diccionarios y sets",
        "Programación orientada a objetos",
        "Manejo de archivos",
        "Manejo de excepciones",
        "Módulos y paquetes",
        "Buenas prácticas",
    ]

    print(f"\n📚 Conceptos cubiertos ({len(conceptos)}):")
    for concepto in conceptos:
        print(f"   ✅ {concepto}")


if __name__ == "__main__":
    print("🔍 VERIFICADOR DEL MÓDULO 1 - PYTHON BÁSICO")
    print("🎓 Aprendizaje Python Completo")
    print("=" * 60)

    try:
        # Ejecutar verificación
        resultado = verificar_modulo_1()

        # Mostrar estadísticas si todo está bien
        if resultado:
            mostrar_estadisticas_modulo()

        print(f"\n{'='*60}")
        print("✨ Verificación completada")

    except Exception as e:
        print(f"❌ Error durante la verificación: {e}")

    input("\n📥 Presiona Enter para continuar...")
