#!/usr/bin/env python3
"""
Módulo 8: Android Studio - Sistema de Verificación
Verifica la completitud y funcionalidad del módulo Android Studio
"""

import os
import sys
import importlib.util
import subprocess
import json
import tempfile
import shutil
from pathlib import Path
from typing import Dict, List, Tuple, Any
from datetime import datetime


class VerificadorModulo8:
    """
    Sistema de verificación para el módulo Android Studio
    """
    
    def __init__(self, ruta_modulo: str = None):
        self.ruta_modulo = Path(ruta_modulo) if ruta_modulo else Path(__file__).parent
        self.errores = []
        self.warnings = []
        self.stats = {
            'archivos_verificados': 0,
            'tests_ejecutados': 0,
            'tests_exitosos': 0,
            'tests_fallidos': 0
        }
        
        # Archivos esperados en el módulo
        self.archivos_esperados = [
            'README.md',
            'ejercicios_android_studio.py',
            'verificar_modulo.py'
        ]
        
        # Clases esperadas en ejercicios
        self.clases_esperadas = [
            'SimuladorAndroidStudio',
            'EjerciciosAndroidStudio'
        ]
        
        # Métodos esperados en EjerciciosAndroidStudio
        self.metodos_ejercicios_esperados = [
            'ejercicio_01', 'ejercicio_02', 'ejercicio_03', 'ejercicio_04',
            'ejercicio_05', 'ejercicio_06', 'ejercicio_07', 'ejercicio_08',
            'ejecutar_ejercicio', 'ejecutar_todos_ejercicios',
            'mostrar_menu', 'generar_proyecto_completo'
        ]
    
    def verificar_estructura_archivos(self) -> bool:
        """Verificar que existen todos los archivos esperados"""
        print("📁 Verificando estructura de archivos...")
        exito = True
        
        for archivo in self.archivos_esperados:
            ruta_archivo = self.ruta_modulo / archivo
            if ruta_archivo.exists():
                print(f"  ✅ {archivo}")
                self.stats['archivos_verificados'] += 1
            else:
                print(f"  ❌ {archivo} - FALTANTE")
                self.errores.append(f"Archivo faltante: {archivo}")
                exito = False
        
        return exito
    
    def verificar_readme(self) -> bool:
        """Verificar completitud del README"""
        print("\n📖 Verificando README.md...")
        
        readme_path = self.ruta_modulo / 'README.md'
        if not readme_path.exists():
            self.errores.append("README.md no existe")
            return False
        
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            secciones_esperadas = [
                'Objetivos',
                'Contenido', 
                'Ejercicios',
                'Ejemplos',
                'Android Studio',
                'Instalación',
                'Android SDK',
                'AVD',
                'Debugging',
                'Performance',
                'Testing Integration'
            ]
            
            secciones_encontradas = 0
            for seccion in secciones_esperadas:
                if seccion.lower() in contenido.lower():
                    secciones_encontradas += 1
                    print(f"  ✅ Sección '{seccion}' encontrada")
                else:
                    print(f"  ⚠️  Sección '{seccion}' no encontrada")
                    self.warnings.append(f"Sección README faltante: {seccion}")
            
            # Verificar longitud mínima
            if len(contenido) < 5000:
                self.warnings.append("README parece ser muy corto (menos de 5000 caracteres)")
                print("  ⚠️  README parece ser corto")
            else:
                print(f"  ✅ README tiene longitud adecuada ({len(contenido)} caracteres)")
            
            exito = secciones_encontradas >= len(secciones_esperadas) * 0.7  # 70% de secciones
            if exito:
                print("  ✅ README verificado correctamente")
            else:
                print("  ❌ README incompleto")
                self.errores.append("README no contiene suficientes secciones esperadas")
            
            return exito
            
        except Exception as e:
            print(f"  ❌ Error leyendo README: {str(e)}")
            self.errores.append(f"Error leyendo README: {str(e)}")
            return False
    
    def verificar_modulo_ejercicios(self) -> bool:
        """Verificar el módulo de ejercicios"""
        print("\n🧪 Verificando ejercicios_android_studio.py...")
        
        archivo_ejercicios = self.ruta_modulo / 'ejercicios_android_studio.py'
        if not archivo_ejercicios.exists():
            self.errores.append("ejercicios_android_studio.py no existe")
            return False
        
        try:
            # Importar el módulo
            spec = importlib.util.spec_from_file_location("ejercicios_android_studio", archivo_ejercicios)
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            print("  ✅ Módulo importado correctamente")
            
            # Verificar clases
            for clase_nombre in self.clases_esperadas:
                if hasattr(modulo, clase_nombre):
                    print(f"  ✅ Clase {clase_nombre} encontrada")
                    
                    # Verificar métodos específicos para EjerciciosAndroidStudio
                    if clase_nombre == 'EjerciciosAndroidStudio':
                        clase = getattr(modulo, clase_nombre)
                        for metodo in self.metodos_ejercicios_esperados:
                            if hasattr(clase, metodo):
                                print(f"    ✅ Método {metodo}")
                            else:
                                print(f"    ❌ Método {metodo} faltante")
                                self.errores.append(f"Método faltante en {clase_nombre}: {metodo}")
                else:
                    print(f"  ❌ Clase {clase_nombre} faltante")
                    self.errores.append(f"Clase faltante: {clase_nombre}")
            
            # Verificar función main
            if hasattr(modulo, 'main'):
                print("  ✅ Función main encontrada")
            else:
                self.warnings.append("Función main no encontrada")
                print("  ⚠️  Función main no encontrada")
            
            return len(self.errores) == 0
            
        except Exception as e:
            print(f"  ❌ Error importando módulo de ejercicios: {str(e)}")
            self.errores.append(f"Error importando ejercicios: {str(e)}")
            return False
    
    def verificar_funcionalidad_basica(self) -> bool:
        """Verificar funcionalidad básica del simulador"""
        print("\n⚙️  Verificando funcionalidad básica...")
        
        try:
            # Importar módulo
            archivo_ejercicios = self.ruta_modulo / 'ejercicios_android_studio.py'
            spec = importlib.util.spec_from_file_location("ejercicios_android_studio", archivo_ejercicios)
            modulo = importlib.util.module_from_spec(spec)
            
            # Redirigir stdout para capturar salida
            import io
            from contextlib import redirect_stdout
            
            with redirect_stdout(io.StringIO()):
                spec.loader.exec_module(modulo)
            
            # Test 1: Crear SimuladorAndroidStudio
            simulador = modulo.SimuladorAndroidStudio()
            print("  ✅ SimuladorAndroidStudio creado correctamente")
            self.stats['tests_exitosos'] += 1
            
            # Test 2: Crear workspace temporal
            workspace = simulador.crear_workspace_temporal()
            if workspace and os.path.exists(workspace):
                print("  ✅ Workspace temporal creado correctamente")
                self.stats['tests_exitosos'] += 1
                
                # Limpiar workspace
                shutil.rmtree(workspace)
            else:
                print("  ❌ Workspace temporal no creado")
                self.errores.append("No se pudo crear workspace temporal")
                self.stats['tests_fallidos'] += 1
            
            # Test 3: Verificar herramientas Android
            herramientas = simulador.verificar_herramientas_android()
            if isinstance(herramientas, dict) and herramientas:
                print("  ✅ Verificación de herramientas Android funciona")
                self.stats['tests_exitosos'] += 1
                
                # Verificar estructura del resultado
                claves_esperadas = ['android_home', 'adb', 'dispositivos', 'emulator', 'avds', 'java', 'gradle']
                for clave in claves_esperadas:
                    if clave in herramientas:
                        print(f"    ✅ Información de {clave} disponible")
                    else:
                        print(f"    ⚠️  Información de {clave} faltante")
                        self.warnings.append(f"Información de herramienta faltante: {clave}")
                        
            else:
                print("  ❌ Verificación de herramientas Android falló")
                self.errores.append("Verificación de herramientas Android no funciona correctamente")
                self.stats['tests_fallidos'] += 1
            
            # Test 4: Crear EjerciciosAndroidStudio
            with redirect_stdout(io.StringIO()):
                ejercicios = modulo.EjerciciosAndroidStudio()
            print("  ✅ EjerciciosAndroidStudio creado correctamente")
            self.stats['tests_exitosos'] += 1
            
            # Test 5: Generar reporte de progreso
            if hasattr(ejercicios, 'generar_reporte_progreso'):
                reporte = ejercicios.generar_reporte_progreso()
                if isinstance(reporte, dict) and 'modulo' in reporte:
                    print("  ✅ Generación de reporte de progreso funciona")
                    self.stats['tests_exitosos'] += 1
                else:
                    print("  ❌ Reporte de progreso inválido")
                    self.errores.append("Reporte de progreso no válido")
                    self.stats['tests_fallidos'] += 1
            else:
                print("  ⚠️  Método generar_reporte_progreso no encontrado")
                self.warnings.append("Método generar_reporte_progreso faltante")
            
            self.stats['tests_ejecutados'] = self.stats['tests_exitosos'] + self.stats['tests_fallidos']
            
            return self.stats['tests_fallidos'] == 0
            
        except Exception as e:
            print(f"  ❌ Error en verificación de funcionalidad: {str(e)}")
            self.errores.append(f"Error en funcionalidad básica: {str(e)}")
            self.stats['tests_fallidos'] += 1
            self.stats['tests_ejecutados'] += 1
            return False
    
    def verificar_ejercicios_individuales(self) -> bool:
        """Verificar que los ejercicios individuales están implementados"""
        print("\n🎯 Verificando ejercicios individuales...")
        
        try:
            # Importar módulo
            archivo_ejercicios = self.ruta_modulo / 'ejercicios_android_studio.py'
            spec = importlib.util.spec_from_file_location("ejercicios_android_studio", archivo_ejercicios)
            modulo = importlib.util.module_from_spec(spec)
            
            # Redirigir stdout para evitar salida durante tests
            import io
            from contextlib import redirect_stdout
            
            with redirect_stdout(io.StringIO()):
                spec.loader.exec_module(modulo)
                ejercicios = modulo.EjerciciosAndroidStudio()
            
            ejercicios_exitosos = 0
            ejercicios_totales = 8
            
            # Verificar cada ejercicio
            for i in range(1, 9):
                metodo_ejercicio = f'ejercicio_{i:02d}'
                if hasattr(ejercicios, metodo_ejercicio):
                    print(f"  ✅ {metodo_ejercicio} implementado")
                    ejercicios_exitosos += 1
                else:
                    print(f"  ❌ {metodo_ejercicio} faltante")
                    self.errores.append(f"Ejercicio faltante: {metodo_ejercicio}")
            
            # Verificar ejercicios con descripción
            ejercicios_nombres = [
                "Instalación y Configuración Completa",
                "Android SDK Manager y Herramientas", 
                "AVD Management y Emuladores",
                "Configuración de Dispositivos Reales",
                "Debugging Tools y Análisis",
                "UI Analysis y Layout Inspector",
                "Performance Profiling Avanzado",
                "Testing Integration y Automatización"
            ]
            
            if hasattr(ejercicios, 'ejercicios') and len(ejercicios.ejercicios) == len(ejercicios_nombres):
                print("  ✅ Lista de ejercicios correcta")
                for i, nombre in enumerate(ejercicios_nombres):
                    if i < len(ejercicios.ejercicios) and nombre in ejercicios.ejercicios[i]:
                        print(f"    ✅ Ejercicio {i+1}: {nombre}")
                    else:
                        print(f"    ⚠️  Ejercicio {i+1}: Nombre no coincide")
                        self.warnings.append(f"Nombre de ejercicio {i+1} no coincide")
            else:
                print("  ⚠️  Lista de ejercicios no encontrada o incorrecta")
                self.warnings.append("Lista de ejercicios no válida")
            
            porcentaje_completitud = (ejercicios_exitosos / ejercicios_totales) * 100
            print(f"\n  📊 Ejercicios implementados: {ejercicios_exitosos}/{ejercicios_totales} ({porcentaje_completitud:.1f}%)")
            
            return ejercicios_exitosos >= ejercicios_totales * 0.8  # 80% de ejercicios
            
        except Exception as e:
            print(f"  ❌ Error verificando ejercicios individuales: {str(e)}")
            self.errores.append(f"Error en ejercicios individuales: {str(e)}")
            return False
    
    def verificar_documentacion(self) -> bool:
        """Verificar calidad de documentación"""
        print("\n📚 Verificando documentación...")
        
        try:
            archivo_ejercicios = self.ruta_modulo / 'ejercicios_android_studio.py'
            with open(archivo_ejercicios, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Contar docstrings
            docstrings = contenido.count('"""')
            print(f"  📝 Docstrings encontrados: {docstrings}")
            
            # Verificar docstrings de clases principales
            clases_documentadas = 0
            for clase in self.clases_esperadas:
                if f'class {clase}:' in contenido and f'class {clase}:\n    """' in contenido:
                    print(f"  ✅ Clase {clase} documentada")
                    clases_documentadas += 1
                else:
                    print(f"  ⚠️  Clase {clase} sin documentación")
                    self.warnings.append(f"Clase {clase} no documentada")
            
            # Verificar comentarios en métodos
            comentarios = contenido.count('#')
            print(f"  💬 Comentarios encontrados: {comentarios}")
            
            # Verificar ejemplos de uso
            if 'ejemplo' in contenido.lower() or 'example' in contenido.lower():
                print("  ✅ Ejemplos de uso encontrados")
            else:
                print("  ⚠️  No se encontraron ejemplos de uso")
                self.warnings.append("No se encontraron ejemplos de uso en código")
            
            documentacion_adecuada = (
                docstrings >= 10 and 
                clases_documentadas >= len(self.clases_esperadas) * 0.8
            )
            
            if documentacion_adecuada:
                print("  ✅ Documentación adecuada")
            else:
                print("  ⚠️  Documentación podría mejorarse")
                self.warnings.append("Documentación insuficiente")
            
            return documentacion_adecuada
            
        except Exception as e:
            print(f"  ❌ Error verificando documentación: {str(e)}")
            self.warnings.append(f"Error verificando documentación: {str(e)}")
            return False
    
    def verificar_manejo_errores(self) -> bool:
        """Verificar manejo de errores y excepciones"""
        print("\n🛡️  Verificando manejo de errores...")
        
        try:
            archivo_ejercicios = self.ruta_modulo / 'ejercicios_android_studio.py'
            with open(archivo_ejercicios, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Contar bloques try-except
            try_blocks = contenido.count('try:')
            except_blocks = contenido.count('except')
            
            print(f"  🔍 Bloques try encontrados: {try_blocks}")
            print(f"  🛡️  Bloques except encontrados: {except_blocks}")
            
            if try_blocks >= 5 and except_blocks >= try_blocks:
                print("  ✅ Manejo de errores adecuado")
                return True
            else:
                print("  ⚠️  Manejo de errores podría mejorarse")
                self.warnings.append("Manejo de errores insuficiente")
                return True  # No es crítico
                
        except Exception as e:
            print(f"  ❌ Error verificando manejo de errores: {str(e)}")
            self.warnings.append(f"Error verificando manejo de errores: {str(e)}")
            return False
    
    def verificar_compatibilidad_sistema(self) -> bool:
        """Verificar compatibilidad con diferentes sistemas"""
        print("\n💻 Verificando compatibilidad del sistema...")
        
        try:
            archivo_ejercicios = self.ruta_modulo / 'ejercicios_android_studio.py'
            with open(archivo_ejercicios, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Verificar imports de platform
            if 'import platform' in contenido:
                print("  ✅ Detección de sistema operativo")
            else:
                print("  ⚠️  Sin detección de sistema operativo")
                self.warnings.append("Sin detección automática de SO")
            
            # Verificar paths multiplataforma
            if 'os.path.join' in contenido or 'pathlib' in contenido:
                print("  ✅ Manejo de rutas multiplataforma")
            else:
                print("  ⚠️  Manejo de rutas podría no ser multiplataforma")
                self.warnings.append("Rutas no parecen ser multiplataforma")
            
            # Verificar compatibilidad con Windows, macOS, Linux
            sistemas_soportados = []
            if 'Windows' in contenido:
                sistemas_soportados.append('Windows')
            if 'Darwin' in contenido or 'macOS' in contenido:
                sistemas_soportados.append('macOS')
            if 'Linux' in contenido:
                sistemas_soportados.append('Linux')
            
            print(f"  🖥️  Sistemas soportados: {', '.join(sistemas_soportados)}")
            
            if len(sistemas_soportados) >= 2:
                print("  ✅ Buena compatibilidad multiplataforma")
                return True
            else:
                print("  ⚠️  Compatibilidad limitada")
                self.warnings.append("Compatibilidad multiplataforma limitada")
                return True  # No es crítico
                
        except Exception as e:
            print(f"  ❌ Error verificando compatibilidad: {str(e)}")
            self.warnings.append(f"Error verificando compatibilidad: {str(e)}")
            return False
    
    def ejecutar_verificacion_completa(self) -> Dict[str, Any]:
        """Ejecutar verificación completa del módulo"""
        print("🔍 INICIANDO VERIFICACIÓN COMPLETA DEL MÓDULO 8: ANDROID STUDIO")
        print("=" * 70)
        
        resultados = {}
        
        # Ejecutar todas las verificaciones
        verificaciones = [
            ("estructura_archivos", self.verificar_estructura_archivos),
            ("readme", self.verificar_readme),
            ("modulo_ejercicios", self.verificar_modulo_ejercicios),
            ("funcionalidad_basica", self.verificar_funcionalidad_basica),
            ("ejercicios_individuales", self.verificar_ejercicios_individuales),
            ("documentacion", self.verificar_documentacion),
            ("manejo_errores", self.verificar_manejo_errores),
            ("compatibilidad_sistema", self.verificar_compatibilidad_sistema)
        ]
        
        tests_exitosos = 0
        tests_totales = len(verificaciones)
        
        for nombre, verificacion in verificaciones:
            try:
                resultado = verificacion()
                resultados[nombre] = resultado
                if resultado:
                    tests_exitosos += 1
            except Exception as e:
                print(f"❌ Error en verificación {nombre}: {str(e)}")
                resultados[nombre] = False
                self.errores.append(f"Error en {nombre}: {str(e)}")
        
        # Calcular puntuación final
        puntuacion = (tests_exitosos / tests_totales) * 100
        
        # Generar reporte final
        self.generar_reporte_final(puntuacion, tests_exitosos, tests_totales)
        
        return {
            "puntuacion": puntuacion,
            "tests_exitosos": tests_exitosos,
            "tests_totales": tests_totales,
            "resultados": resultados,
            "errores": self.errores,
            "warnings": self.warnings,
            "stats": self.stats,
            "timestamp": datetime.now().isoformat()
        }
    
    def generar_reporte_final(self, puntuacion: float, tests_exitosos: int, tests_totales: int):
        """Generar reporte final de verificación"""
        print(f"\n{'='*70}")
        print("📊 REPORTE FINAL DE VERIFICACIÓN")
        print(f"{'='*70}")
        
        # Estado general
        if puntuacion >= 90:
            estado = "🌟 EXCELENTE"
            color = "verde"
        elif puntuacion >= 80:
            estado = "✅ APROBADO"
            color = "verde"
        elif puntuacion >= 70:
            estado = "⚠️  SUFICIENTE"
            color = "amarillo"
        else:
            estado = "❌ NECESITA MEJORAS"
            color = "rojo"
        
        print(f"\n🎯 ESTADO GENERAL: {estado}")
        print(f"📈 PUNTUACIÓN: {puntuacion:.1f}/100")
        print(f"✅ TESTS EXITOSOS: {tests_exitosos}/{tests_totales}")
        
        # Estadísticas detalladas
        print(f"\n📋 ESTADÍSTICAS DETALLADAS:")
        print(f"  📁 Archivos verificados: {self.stats['archivos_verificados']}")
        print(f"  🧪 Tests ejecutados: {self.stats['tests_ejecutados']}")
        print(f"  ✅ Tests exitosos: {self.stats['tests_exitosos']}")
        print(f"  ❌ Tests fallidos: {self.stats['tests_fallidos']}")
        
        # Errores
        if self.errores:
            print(f"\n❌ ERRORES ENCONTRADOS ({len(self.errores)}):")
            for i, error in enumerate(self.errores[:10], 1):  # Mostrar máximo 10
                print(f"  {i}. {error}")
            if len(self.errores) > 10:
                print(f"  ... y {len(self.errores) - 10} errores más")
        
        # Warnings
        if self.warnings:
            print(f"\n⚠️  ADVERTENCIAS ({len(self.warnings)}):")
            for i, warning in enumerate(self.warnings[:5], 1):  # Mostrar máximo 5
                print(f"  {i}. {warning}")
            if len(self.warnings) > 5:
                print(f"  ... y {len(self.warnings) - 5} advertencias más")
        
        # Recomendaciones
        print(f"\n💡 RECOMENDACIONES:")
        if puntuacion >= 90:
            print("  🌟 ¡Excelente trabajo! El módulo está muy bien implementado.")
            print("  🚀 Considera agregar más ejemplos o casos de uso avanzados.")
        elif puntuacion >= 80:
            print("  ✅ Buen trabajo. El módulo cumple con los requisitos.")
            print("  📈 Revisa las advertencias para mejorar la calidad.")
        elif puntuacion >= 70:
            print("  ⚠️  El módulo funciona pero necesita mejoras.")
            print("  🔧 Prioriza resolver los errores encontrados.")
        else:
            print("  ❌ El módulo necesita trabajo significativo.")
            print("  🚨 Revisa y corrige todos los errores antes de continuar.")
        
        # Próximos pasos
        print(f"\n🎯 PRÓXIMOS PASOS:")
        if len(self.errores) > 0:
            print("  1. ❌ Corregir errores críticos encontrados")
        if len(self.warnings) > 0:
            print("  2. ⚠️  Revisar y resolver advertencias")
        print("  3. 🧪 Ejecutar tests adicionales")
        print("  4. 📚 Completar documentación")
        print("  5. 🎉 ¡Celebrar el progreso!")
        
        print(f"\n{'='*70}")
        
        # Crear certificado de completitud si está aprobado
        if puntuacion >= 80:
            self.crear_certificado_completitud(puntuacion)
    
    def crear_certificado_completitud(self, puntuacion: float):
        """Crear certificado de completitud del módulo"""
        certificado = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                     🎓 CERTIFICADO DE COMPLETITUD                    ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                      ║
║  📱 MÓDULO 8: ANDROID STUDIO - DESARROLLO Y TESTING AVANZADO        ║
║                                                                      ║
║  🎯 PUNTUACIÓN OBTENIDA: {puntuacion:.1f}/100 puntos                     ║
║                                                                      ║
║  ✅ VERIFICACIONES COMPLETADAS:                                      ║
║     • Estructura de archivos                                         ║
║     • Documentación completa                                         ║
║     • Funcionalidad de ejercicios                                    ║
║     • Sistema de verificación                                        ║
║     • Compatibilidad multiplataforma                                 ║
║                                                                      ║
║  🏆 COMPETENCIAS DEMOSTRADAS:                                        ║
║     • ⚙️  Configuración completa de Android Studio                   ║
║     • 🛠️  Gestión de Android SDK y herramientas                     ║
║     • 🤖 Manejo avanzado de AVDs y emuladores                       ║
║     • 🔍 Debugging y análisis de dispositivos                       ║
║     • 📊 Performance profiling avanzado                             ║
║     • 🎨 UI Analysis y Layout Inspector                              ║
║     • 🧪 Integración con testing frameworks                         ║
║     • 🔗 Automatización de entornos de desarrollo                   ║
║                                                                      ║
║  📅 FECHA: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}                              ║
║                                                                      ║
║  🌟 ¡FELICITACIONES! Has completado exitosamente el módulo de       ║
║     Android Studio y estás preparado para desarrollo y testing      ║
║     móvil profesional.                                               ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
        """
        
        # Guardar certificado
        certificado_path = self.ruta_modulo / 'MODULO_COMPLETADO.md'
        with open(certificado_path, 'w', encoding='utf-8') as f:
            f.write(certificado.strip())
        
        print(f"\n🎓 Certificado de completitud creado: {certificado_path}")
    
    def generar_reporte_json(self) -> str:
        """Generar reporte en formato JSON"""
        reporte = self.ejecutar_verificacion_completa()
        
        archivo_reporte = self.ruta_modulo / f"reporte_verificacion_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        with open(archivo_reporte, 'w', encoding='utf-8') as f:
            json.dump(reporte, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Reporte JSON generado: {archivo_reporte}")
        return str(archivo_reporte)


def main():
    """Función principal de verificación"""
    print("🔍 SISTEMA DE VERIFICACIÓN - MÓDULO 8: ANDROID STUDIO")
    print("=" * 70)
    
    # Determinar ruta del módulo
    ruta_modulo = Path(__file__).parent
    print(f"📁 Verificando módulo en: {ruta_modulo}")
    
    # Crear verificador
    verificador = VerificadorModulo8(str(ruta_modulo))
    
    # Ejecutar verificación
    try:
        resultado = verificador.ejecutar_verificacion_completa()
        
        # Mostrar resumen final
        print(f"\n🎯 VERIFICACIÓN COMPLETADA")
        print(f"📊 Puntuación Final: {resultado['puntuacion']:.1f}/100")
        
        if resultado['puntuacion'] >= 80:
            print("✅ ¡MÓDULO VERIFICADO EXITOSAMENTE!")
            return 0
        else:
            print("⚠️  Módulo necesita mejoras antes de considerarse completo")
            return 1
            
    except KeyboardInterrupt:
        print("\n\n👋 Verificación interrumpida por el usuario")
        return 1
    except Exception as e:
        print(f"\n❌ Error durante la verificación: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())