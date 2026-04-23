"""
Ejercicio 3: Analizador de Texto
==============================

Un analizador de texto que procesa archivos y genera estadísticas.

Objetivos:
- Manipulación avanzada de strings
- Uso de expresiones regulares
- Diccionarios para conteo
- Manejo de múltiples archivos
- Generación de reportes
"""

import json
import os
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class AnalizadorTexto:
    """Clase principal para analizar texto y generar estadísticas"""

    def __init__(self):
        self.estadisticas = {}
        self.palabras_vacias = {
            "el",
            "la",
            "de",
            "que",
            "y",
            "a",
            "en",
            "un",
            "es",
            "se",
            "no",
            "te",
            "lo",
            "le",
            "da",
            "su",
            "por",
            "son",
            "con",
            "para",
            "al",
            "me",
            "una",
            "del",
            "los",
            "las",
            "mi",
            "tu",
            "si",
            "ni",
            "ya",
            "o",
            "pero",
            "como",
            "más",
            "muy",
            "todo",
            "tan",
            "él",
            "yo",
            "este",
            "esta",
            "ese",
            "esa",
            "fue",
            "ser",
            "tiene",
            "han",
            "hay",
        }

    def limpiar_texto(self, texto: str) -> str:
        """Limpia el texto removiendo caracteres especiales"""
        # Convertir a minúsculas
        texto_limpio = texto.lower()

        # Remover caracteres especiales pero mantener espacios y letras acentuadas
        texto_limpio = re.sub(r"[^\w\sáéíóúüñ]", " ", texto_limpio)

        # Remover espacios múltiples
        texto_limpio = re.sub(r"\s+", " ", texto_limpio)

        return texto_limpio.strip()

    def contar_palabras(self, texto: str) -> Dict[str, int]:
        """Cuenta la frecuencia de palabras en el texto"""
        texto_limpio = self.limpiar_texto(texto)
        palabras = texto_limpio.split()

        # Filtrar palabras vacías y muy cortas
        palabras_filtradas = [
            palabra
            for palabra in palabras
            if palabra not in self.palabras_vacias and len(palabra) > 2
        ]

        return dict(Counter(palabras_filtradas))

    def analizar_legibilidad(self, texto: str) -> Dict[str, float]:
        """Calcula métricas básicas de legibilidad"""
        oraciones = re.split(r"[.!?]+", texto)
        oraciones = [o.strip() for o in oraciones if o.strip()]

        palabras = self.limpiar_texto(texto).split()

        # Métricas básicas
        num_oraciones = len(oraciones)
        num_palabras = len(palabras)
        num_caracteres = len(texto.replace(" ", ""))

        # Evitar división por cero
        if num_oraciones == 0 or num_palabras == 0:
            return {
                "palabras_por_oracion": 0,
                "caracteres_por_palabra": 0,
                "nivel_legibilidad": "N/A",
            }

        palabras_por_oracion = num_palabras / num_oraciones
        caracteres_por_palabra = num_caracteres / num_palabras

        # Nivel de legibilidad simplificado
        if palabras_por_oracion <= 15 and caracteres_por_palabra <= 5:
            nivel = "Fácil"
        elif palabras_por_oracion <= 25 and caracteres_por_palabra <= 7:
            nivel = "Medio"
        else:
            nivel = "Difícil"

        return {
            "palabras_por_oracion": round(palabras_por_oracion, 2),
            "caracteres_por_palabra": round(caracteres_por_palabra, 2),
            "nivel_legibilidad": nivel,
        }

    def analizar_archivo(self, ruta_archivo: str) -> Dict:
        """Analiza un archivo de texto completo"""
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                contenido = archivo.read()
        except FileNotFoundError:
            return {"error": f"Archivo no encontrado: {ruta_archivo}"}
        except UnicodeDecodeError:
            try:
                # Intentar con otra codificación
                with open(ruta_archivo, "r", encoding="latin1") as archivo:
                    contenido = archivo.read()
            except:
                return {"error": f"Error de codificación en: {ruta_archivo}"}
        except Exception as e:
            return {"error": f"Error leyendo archivo: {e}"}

        # Estadísticas básicas
        lineas = contenido.split("\n")
        palabras_todas = re.findall(r"\w+", contenido.lower())

        estadisticas = {
            "archivo": Path(ruta_archivo).name,
            "ruta_completa": ruta_archivo,
            "lineas": len(lineas),
            "lineas_no_vacias": len([l for l in lineas if l.strip()]),
            "caracteres_total": len(contenido),
            "caracteres_sin_espacios": len(contenido.replace(" ", "")),
            "palabras_total": len(palabras_todas),
            "palabras_unicas": len(set(palabras_todas)),
        }

        # Análisis de frecuencia de palabras
        frecuencia_palabras = self.contar_palabras(contenido)
        estadisticas["palabras_mas_frecuentes"] = dict(
            Counter(frecuencia_palabras).most_common(10)
        )

        # Análisis de legibilidad
        estadisticas["legibilidad"] = self.analizar_legibilidad(contenido)

        # Estadísticas adicionales
        estadisticas["longitud_promedio_linea"] = (
            sum(len(linea) for linea in lineas) / len(lineas) if lineas else 0
        )

        # Análisis de mayúsculas/minúsculas
        mayusculas = sum(1 for c in contenido if c.isupper())
        minusculas = sum(1 for c in contenido if c.islower())
        estadisticas["mayusculas"] = mayusculas
        estadisticas["minusculas"] = minusculas

        return estadisticas

    def analizar_directorio(
        self, ruta_directorio: str, extensiones: List[str] = None
    ) -> List[Dict]:
        """Analiza todos los archivos de texto en un directorio"""
        if extensiones is None:
            extensiones = [".txt", ".md", ".csv", ".py", ".html", ".xml"]

        directorio = Path(ruta_directorio)
        if not directorio.exists():
            return [{"error": f"Directorio no existe: {ruta_directorio}"}]

        resultados = []
        archivos_procesados = 0

        for archivo in directorio.rglob("*"):
            if archivo.is_file() and archivo.suffix.lower() in extensiones:
                print(f"🔍 Analizando: {archivo.name}")
                resultado = self.analizar_archivo(str(archivo))
                resultados.append(resultado)
                archivos_procesados += 1

        print(f"✅ Procesados {archivos_procesados} archivos")
        return resultados

    def comparar_archivos(self, archivo1: str, archivo2: str) -> Dict:
        """Compara las estadísticas entre dos archivos"""
        stats1 = self.analizar_archivo(archivo1)
        stats2 = self.analizar_archivo(archivo2)

        if "error" in stats1 or "error" in stats2:
            return {"error": "Error analizando uno o ambos archivos"}

        comparacion = {
            "archivo1": stats1["archivo"],
            "archivo2": stats2["archivo"],
            "comparacion": {},
        }

        # Comparar métricas numéricas
        metricas = ["lineas", "caracteres_total", "palabras_total", "palabras_unicas"]

        for metrica in metricas:
            valor1 = stats1[metrica]
            valor2 = stats2[metrica]
            diferencia = valor2 - valor1
            porcentaje = (diferencia / valor1 * 100) if valor1 > 0 else 0

            comparacion["comparacion"][metrica] = {
                "archivo1": valor1,
                "archivo2": valor2,
                "diferencia": diferencia,
                "porcentaje_cambio": round(porcentaje, 2),
            }

        return comparacion

    def generar_reporte_html(
        self, estadisticas: Dict, archivo_salida: str = "reporte_texto.html"
    ):
        """Genera un reporte HTML con las estadísticas"""
        html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reporte de Análisis de Texto</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
        h1, h2 {{ color: #333; }}
        .stat {{ background: #e8f4fd; padding: 10px; margin: 10px 0; border-radius: 5px; }}
        .stat-label {{ font-weight: bold; color: #2c3e50; }}
        .stat-value {{ color: #27ae60; font-size: 1.2em; }}
        .palabras-frecuentes {{ background: #fff3cd; padding: 15px; border-radius: 5px; }}
        .legibilidad {{ background: #d1ecf1; padding: 15px; border-radius: 5px; }}
        .error {{ background: #f8d7da; color: #721c24; padding: 10px; border-radius: 5px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 10px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Reporte de Análisis de Texto</h1>
        <p><strong>Archivo:</strong> {estadisticas.get('archivo', 'N/A')}</p>
        <p><strong>Fecha de análisis:</strong> {estadisticas.get('fecha_analisis', 'N/A')}</p>
        
        <h2>📈 Estadísticas Generales</h2>
        <div class="stat">
            <span class="stat-label">Total de líneas:</span>
            <span class="stat-value">{estadisticas.get('lineas', 0)}</span>
        </div>
        <div class="stat">
            <span class="stat-label">Líneas no vacías:</span>
            <span class="stat-value">{estadisticas.get('lineas_no_vacias', 0)}</span>
        </div>
        <div class="stat">
            <span class="stat-label">Total de caracteres:</span>
            <span class="stat-value">{estadisticas.get('caracteres_total', 0):,}</span>
        </div>
        <div class="stat">
            <span class="stat-label">Total de palabras:</span>
            <span class="stat-value">{estadisticas.get('palabras_total', 0):,}</span>
        </div>
        <div class="stat">
            <span class="stat-label">Palabras únicas:</span>
            <span class="stat-value">{estadisticas.get('palabras_unicas', 0):,}</span>
        </div>
        
        <h2>🏆 Palabras Más Frecuentes</h2>
        <div class="palabras-frecuentes">
            <table>
                <tr><th>Palabra</th><th>Frecuencia</th></tr>
"""

        # Agregar palabras frecuentes
        palabras_freq = estadisticas.get("palabras_mas_frecuentes", {})
        for palabra, frecuencia in list(palabras_freq.items())[:10]:
            html += f"<tr><td>{palabra}</td><td>{frecuencia}</td></tr>"

        # Agregar información de legibilidad
        legibilidad = estadisticas.get("legibilidad", {})
        html += f"""
            </table>
        </div>
        
        <h2>📖 Análisis de Legibilidad</h2>
        <div class="legibilidad">
            <div class="stat">
                <span class="stat-label">Palabras por oración:</span>
                <span class="stat-value">{legibilidad.get('palabras_por_oracion', 0)}</span>
            </div>
            <div class="stat">
                <span class="stat-label">Caracteres por palabra:</span>
                <span class="stat-value">{legibilidad.get('caracteres_por_palabra', 0)}</span>
            </div>
            <div class="stat">
                <span class="stat-label">Nivel de legibilidad:</span>
                <span class="stat-value">{legibilidad.get('nivel_legibilidad', 'N/A')}</span>
            </div>
        </div>
    </div>
</body>
</html>
"""

        try:
            with open(archivo_salida, "w", encoding="utf-8") as archivo:
                archivo.write(html)
            print(f"📄 Reporte HTML generado: {archivo_salida}")
        except Exception as e:
            print(f"❌ Error generando reporte HTML: {e}")


def crear_archivo_ejemplo():
    """Crea un archivo de ejemplo para probar el analizador"""
    contenido_ejemplo = """
La programación en Python es una de las habilidades más valiosas en el mundo tecnológico actual.
Python se destaca por su sintaxis clara y legible, lo que lo hace ideal para principiantes.

Las ventajas de Python incluyen:
1. Sintaxis simple y fácil de aprender
2. Gran comunidad de desarrolladores
3. Amplia biblioteca estándar
4. Multiplataforma

Python se utiliza en muchos campos:
- Desarrollo web con frameworks como Django y Flask
- Ciencia de datos y análisis con pandas y NumPy
- Inteligencia artificial y machine learning con TensorFlow y scikit-learn
- Automatización de tareas y scripting

El ecosistema de Python es rico y diverso. Hay bibliotecas para casi cualquier tarea que puedas imaginar.
Desde crear aplicaciones web hasta procesar imágenes, Python tiene las herramientas necesarias.

¿Por qué elegir Python? Es versátil, potente y tiene una curva de aprendizaje suave.
La comunidad es acogedora y siempre dispuesta a ayudar a los nuevos programadores.
"""

    with open("texto_ejemplo.txt", "w", encoding="utf-8") as archivo:
        archivo.write(contenido_ejemplo)

    print("📄 Archivo de ejemplo creado: texto_ejemplo.txt")


def menu_principal():
    """Menú principal del analizador de texto"""
    analizador = AnalizadorTexto()

    print("📊 ¡Bienvenido al Analizador de Texto!")

    while True:
        print("\n" + "=" * 50)
        print("📊 ANALIZADOR DE TEXTO")
        print("=" * 50)
        print("1. 📄 Analizar archivo individual")
        print("2. 📁 Analizar directorio")
        print("3. ⚖️  Comparar dos archivos")
        print("4. 📋 Crear archivo de ejemplo")
        print("5. 📊 Generar reporte HTML")
        print("6. 🚪 Salir")
        print("=" * 50)

        try:
            opcion = input("🎯 Elige una opción (1-6): ").strip()

            if opcion == "1":
                # Analizar archivo individual
                archivo = input("📄 Ruta del archivo a analizar: ").strip()

                if not archivo:
                    print("❌ Ruta de archivo vacía")
                    continue

                print(f"🔍 Analizando archivo: {archivo}")
                resultado = analizador.analizar_archivo(archivo)

                if "error" in resultado:
                    print(f"❌ {resultado['error']}")
                else:
                    print("\n📊 RESULTADOS DEL ANÁLISIS")
                    print("=" * 40)
                    print(f"📄 Archivo: {resultado['archivo']}")
                    print(f"📝 Líneas totales: {resultado['lineas']}")
                    print(f"📝 Líneas no vacías: {resultado['lineas_no_vacias']}")
                    print(f"🔤 Caracteres totales: {resultado['caracteres_total']:,}")
                    print(f"📖 Palabras totales: {resultado['palabras_total']:,}")
                    print(f"🆔 Palabras únicas: {resultado['palabras_unicas']:,}")

                    # Mostrar palabras más frecuentes
                    print(f"\n🏆 TOP 5 PALABRAS MÁS FRECUENTES:")
                    for i, (palabra, freq) in enumerate(
                        list(resultado["palabras_mas_frecuentes"].items())[:5], 1
                    ):
                        print(f"  {i}. '{palabra}' → {freq} veces")

                    # Mostrar legibilidad
                    legibilidad = resultado["legibilidad"]
                    print(f"\n📖 LEGIBILIDAD:")
                    print(
                        f"  📏 Palabras por oración: {legibilidad['palabras_por_oracion']}"
                    )
                    print(
                        f"  📏 Caracteres por palabra: {legibilidad['caracteres_por_palabra']}"
                    )
                    print(f"  🎯 Nivel: {legibilidad['nivel_legibilidad']}")

            elif opcion == "2":
                # Analizar directorio
                directorio = input("📁 Ruta del directorio a analizar: ").strip()

                if not directorio:
                    directorio = "."  # Directorio actual

                extensiones_input = input(
                    "📝 Extensiones a incluir (ej: .txt,.py,.md) o Enter para todas: "
                ).strip()

                if extensiones_input:
                    extensiones = [ext.strip() for ext in extensiones_input.split(",")]
                else:
                    extensiones = None

                print(f"🔍 Analizando directorio: {directorio}")
                resultados = analizador.analizar_directorio(directorio, extensiones)

                archivos_exitosos = [r for r in resultados if "error" not in r]

                if not archivos_exitosos:
                    print("❌ No se pudieron analizar archivos")
                    continue

                print(f"\n📊 RESUMEN DEL DIRECTORIO")
                print("=" * 50)
                print(f"📁 Directorio: {directorio}")
                print(f"📄 Archivos analizados: {len(archivos_exitosos)}")

                # Estadísticas agregadas
                total_lineas = sum(r["lineas"] for r in archivos_exitosos)
                total_palabras = sum(r["palabras_total"] for r in archivos_exitosos)
                total_caracteres = sum(r["caracteres_total"] for r in archivos_exitosos)

                print(f"📝 Total líneas: {total_lineas:,}")
                print(f"📖 Total palabras: {total_palabras:,}")
                print(f"🔤 Total caracteres: {total_caracteres:,}")

                # Mostrar archivos más grandes
                archivos_ordenados = sorted(
                    archivos_exitosos, key=lambda x: x["palabras_total"], reverse=True
                )
                print(f"\n🏆 TOP 3 ARCHIVOS MÁS LARGOS:")
                for i, archivo in enumerate(archivos_ordenados[:3], 1):
                    print(
                        f"  {i}. {archivo['archivo']} → {archivo['palabras_total']:,} palabras"
                    )

            elif opcion == "3":
                # Comparar archivos
                archivo1 = input("📄 Primer archivo: ").strip()
                archivo2 = input("📄 Segundo archivo: ").strip()

                if not archivo1 or not archivo2:
                    print("❌ Ambos archivos son requeridos")
                    continue

                print("🔍 Comparando archivos...")
                comparacion = analizador.comparar_archivos(archivo1, archivo2)

                if "error" in comparacion:
                    print(f"❌ {comparacion['error']}")
                    continue

                print(f"\n⚖️  COMPARACIÓN DE ARCHIVOS")
                print("=" * 50)
                print(f"📄 Archivo 1: {comparacion['archivo1']}")
                print(f"📄 Archivo 2: {comparacion['archivo2']}")

                for metrica, datos in comparacion["comparacion"].items():
                    print(f"\n📊 {metrica.replace('_', ' ').title()}:")
                    print(f"  Archivo 1: {datos['archivo1']:,}")
                    print(f"  Archivo 2: {datos['archivo2']:,}")
                    print(f"  Diferencia: {datos['diferencia']:,}")

                    if datos["porcentaje_cambio"] > 0:
                        print(f"  Cambio: +{datos['porcentaje_cambio']}% 📈")
                    elif datos["porcentaje_cambio"] < 0:
                        print(f"  Cambio: {datos['porcentaje_cambio']}% 📉")
                    else:
                        print(f"  Cambio: Sin cambio ➡️")

            elif opcion == "4":
                # Crear archivo de ejemplo
                crear_archivo_ejemplo()

            elif opcion == "5":
                # Generar reporte HTML
                archivo = input("📄 Archivo para generar reporte: ").strip()

                if not archivo:
                    print("❌ Archivo requerido")
                    continue

                resultado = analizador.analizar_archivo(archivo)

                if "error" in resultado:
                    print(f"❌ {resultado['error']}")
                    continue

                # Agregar fecha de análisis
                from datetime import datetime

                resultado["fecha_analisis"] = datetime.now().strftime(
                    "%d/%m/%Y %H:%M:%S"
                )

                nombre_reporte = f"reporte_{Path(archivo).stem}.html"
                analizador.generar_reporte_html(resultado, nombre_reporte)

            elif opcion == "6":
                print("\n📊 ¡Gracias por usar el Analizador de Texto!")
                print("📈 Que tengas un análisis productivo")
                break

            else:
                print("❌ Opción no válida. Elige una opción del 1 al 6")

        except KeyboardInterrupt:
            print("\n\n⚠️ Programa interrumpido por el usuario")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

        # Pausa para leer resultados
        if opcion != "6":
            input("\n📥 Presiona Enter para continuar...")


# Funciones de utilidad adicionales


def analisis_rapido(archivo: str):
    """Función para análisis rápido desde línea de comandos"""
    analizador = AnalizadorTexto()
    resultado = analizador.analizar_archivo(archivo)

    if "error" in resultado:
        print(f"❌ {resultado['error']}")
        return

    print(f"📄 {resultado['archivo']}")
    print(
        f"Líneas: {resultado['lineas']} | Palabras: {resultado['palabras_total']} | Caracteres: {resultado['caracteres_total']}"
    )

    # Top 3 palabras
    top_palabras = list(resultado["palabras_mas_frecuentes"].items())[:3]
    print(f"Top palabras: {', '.join([f'{p}({f})' for p, f in top_palabras])}")


if __name__ == "__main__":
    import sys

    # Si se pasa un archivo como argumento, hacer análisis rápido
    if len(sys.argv) > 1:
        analisis_rapido(sys.argv[1])
    else:
        menu_principal()
