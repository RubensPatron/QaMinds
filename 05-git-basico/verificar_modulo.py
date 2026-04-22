#!/usr/bin/env python3
"""
Verificador del Módulo 5: Git Básico
Sistema de verificación automática de completitud del módulo
"""

import os
import sys
import subprocess
import ast
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Any


class VerificadorGit:
    """
    Verificador completo del módulo de Git Básico
    """
    
    def __init__(self):
        self.directorio_modulo = Path(__file__).parent
        self.errores = []
        self.advertencias = []
        self.componentes_verificados = []
        self.tests_ejecutados = 0
        self.tests_exitosos = 0
    
    def imprimir_header(self):
        """Imprimir header del verificador"""
        print("🔍 VERIFICADOR MÓDULO 5: GIT BÁSICO")
        print("=" * 50)
    
    def verificar_estructura_modulo(self) -> bool:
        """Verificar que existen todos los archivos necesarios del módulo"""
        print("\n📁 Verificando estructura del módulo...")
        
        archivos_requeridos = [
            "README.md",
            "ejercicios_git.py"
        ]
        
        todos_presentes = True
        
        for archivo in archivos_requeridos:
            ruta_archivo = self.directorio_modulo / archivo
            if ruta_archivo.exists():
                print(f"✅ {archivo}")
                self.componentes_verificados.append(archivo)
            else:
                print(f"❌ {archivo} - FALTANTE")
                self.errores.append(f"Archivo faltante: {archivo}")
                todos_presentes = False
        
        return todos_presentes
    
    def verificar_contenido_archivos(self) -> bool:
        """Verificar el contenido de los archivos principales"""
        print("\n📄 Verificando contenido de archivos...")
        
        # Verificar README.md
        readme_path = self.directorio_modulo / "README.md"
        if readme_path.exists():
            try:
                content = readme_path.read_text(encoding='utf-8')
                
                # Verificar secciones importantes
                secciones_requeridas = [
                    "Git Básico",
                    "Configuración Inicial", 
                    "Comandos Básicos",
                    "Trabajar con Branches",
                    "Repositorios Remotos",
                    "Ejercicios Prácticos"
                ]
                
                for seccion in secciones_requeridas:
                    if seccion.lower() in content.lower():
                        self.tests_exitosos += 1
                    else:
                        self.advertencias.append(f"Sección posiblemente faltante en README: {seccion}")
                    self.tests_ejecutados += 1
                
                print("✅ README.md verificado")
                
            except Exception as e:
                print(f"❌ Error leyendo README.md: {str(e)}")
                self.errores.append(f"Error en README.md: {str(e)}")
                return False
        
        # Verificar ejercicios_git.py
        ejercicios_path = self.directorio_modulo / "ejercicios_git.py"
        if ejercicios_path.exists():
            try:
                content = ejercicios_path.read_text(encoding='utf-8')
                
                # Verificar clases principales
                clases_requeridas = ["SimuladorGit", "EjerciciosGit"]
                for clase in clases_requeridas:
                    if f"class {clase}" in content:
                        self.tests_exitosos += 1
                    else:
                        self.errores.append(f"Clase faltante: {clase}")
                    self.tests_ejecutados += 1
                
                print("✅ ejercicios_git.py verificado")
                
            except Exception as e:
                print(f"❌ Error leyendo ejercicios_git.py: {str(e)}")
                self.errores.append(f"Error en ejercicios_git.py: {str(e)}")
                return False
        
        return len(self.errores) == 0
    
    def verificar_sintaxis_python(self) -> bool:
        """Verificar que la sintaxis Python es válida"""
        print("\n🐍 Verificando sintaxis Python...")
        
        archivos_python = [
            "ejercicios_git.py"
        ]
        
        sintaxis_valida = True
        
        for archivo in archivos_python:
            ruta_archivo = self.directorio_modulo / archivo
            if ruta_archivo.exists():
                try:
                    with open(ruta_archivo, 'r', encoding='utf-8') as f:
                        contenido = f.read()
                    
                    # Intentar parsear el código
                    ast.parse(contenido)
                    print(f"✅ Sintaxis Python válida: {archivo}")
                    self.tests_exitosos += 1
                    
                except SyntaxError as e:
                    print(f"❌ Error de sintaxis en {archivo}: {str(e)}")
                    self.errores.append(f"Error de sintaxis en {archivo}: {str(e)}")
                    sintaxis_valida = False
                except Exception as e:
                    print(f"❌ Error procesando {archivo}: {str(e)}")
                    self.errores.append(f"Error en {archivo}: {str(e)}")
                    sintaxis_valida = False
                
                self.tests_ejecutados += 1
        
        return sintaxis_valida
    
    def verificar_funcionalidad_basica(self) -> bool:
        """Verificar funcionalidad básica del sistema de ejercicios"""
        print("\n⚙️  Verificando funcionalidad...")
        
        try:
            # Importar el módulo de ejercicios
            sys.path.insert(0, str(self.directorio_modulo))
            from ejercicios_git import EjerciciosGit, SimuladorGit
            
            # Verificar que las clases se pueden instanciar
            simulador = SimuladorGit()
            ejercicios = EjerciciosGit()
            
            print("✅ EjerciciosGit instanciado correctamente")
            self.tests_exitosos += 1
            self.tests_ejecutados += 1
            
            # Verificar métodos principales
            metodos_requeridos = [
                "mostrar_menu",
                "ejecutar_ejercicio",
                "ejercicio_01",
                "ejercicio_02",
                "ejercicio_03",
                "verificar_configuracion_git"
            ]
            
            for metodo in metodos_requeridos:
                if hasattr(ejercicios, metodo):
                    print(f"✅ Método {metodo} disponible")
                    self.tests_exitosos += 1
                else:
                    print(f"❌ Método {metodo} faltante")
                    self.errores.append(f"Método faltante: {metodo}")
                self.tests_ejecutados += 1
            
            # Verificar funcionalidad del simulador
            if hasattr(simulador, 'verificar_git_instalado'):
                print("✅ Método verificar_git_instalado disponible")
                self.tests_exitosos += 1
            else:
                self.errores.append("Método verificar_git_instalado faltante")
            self.tests_ejecutados += 1
            
            return len(self.errores) == 0
            
        except ImportError as e:
            print(f"❌ Error importando ejercicios_git: {str(e)}")
            self.errores.append(f"Error de importación: {str(e)}")
            return False
        except Exception as e:
            print(f"❌ Error verificando funcionalidad: {str(e)}")
            self.errores.append(f"Error de funcionalidad: {str(e)}")
            return False
    
    def verificar_git_disponible(self) -> bool:
        """Verificar si Git está disponible en el sistema"""
        print("\n🔧 Verificando disponibilidad de Git...")
        
        try:
            result = subprocess.run(['git', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                version = result.stdout.strip()
                print(f"✅ Git disponible: {version}")
                self.tests_exitosos += 1
            else:
                print("⚠️  Git no está disponible en PATH")
                self.advertencias.append("Git no disponible (requerido para ejercicios completos)")
        except FileNotFoundError:
            print("⚠️  Git no está instalado")
            self.advertencias.append("Git no instalado (requerido para ejercicios)")
        except subprocess.TimeoutExpired:
            print("⚠️  Timeout verificando Git")
            self.advertencias.append("Timeout verificando Git")
        except Exception as e:
            print(f"⚠️  Error verificando Git: {str(e)}")
            self.advertencias.append(f"Error verificando Git: {str(e)}")
        
        self.tests_ejecutados += 1
        return True  # No es crítico para el módulo
    
    def ejecutar_tests_integracion(self) -> bool:
        """Ejecutar tests de integración básicos"""
        print("\n🔗 Ejecutando tests de integración...")
        
        try:
            sys.path.insert(0, str(self.directorio_modulo))
            from ejercicios_git import EjerciciosGit
            
            print("🧪 Ejecutando tests de funcionalidad básica...")
            
            # Test 1: Inicialización correcta
            ejercicios = EjerciciosGit()
            if ejercicios and len(ejercicios.ejercicios) == 10:
                print("  ✅ Inicialización correcta con 10 ejercicios")
                self.tests_exitosos += 1
            else:
                print("  ❌ Inicialización incorrecta")
                self.errores.append("Inicialización de EjerciciosGit incorrecta")
            self.tests_ejecutados += 1
            
            # Test 2: Verificar que el simulador funciona
            if hasattr(ejercicios.simulador, 'verificar_git_instalado'):
                git_disponible = ejercicios.simulador.verificar_git_instalado()
                print(f"  ✅ Verificación de Git: {git_disponible}")
                self.tests_exitosos += 1
            else:
                print("  ❌ Simulador no funciona correctamente")
                self.errores.append("Simulador de Git no funcional")
            self.tests_ejecutados += 1
            
            # Test 3: Verificar workspace temporal
            if hasattr(ejercicios.simulador, 'crear_workspace_temporal'):
                workspace = ejercicios.simulador.crear_workspace_temporal()
                if workspace and os.path.exists(workspace):
                    print("  ✅ Creación de workspace temporal funciona")
                    self.tests_exitosos += 1
                    
                    # Limpiar workspace
                    import shutil
                    shutil.rmtree(workspace)
                else:
                    print("  ❌ Creación de workspace temporal falla")
                    self.errores.append("No se puede crear workspace temporal")
            else:
                print("  ❌ Método crear_workspace_temporal no disponible")
                self.errores.append("Método crear_workspace_temporal faltante")
            self.tests_ejecutados += 1
            
            # Test 4: Verificar generación de reporte
            if hasattr(ejercicios, 'generar_reporte_progreso'):
                reporte = ejercicios.generar_reporte_progreso()
                if isinstance(reporte, dict) and 'modulo' in reporte:
                    print("  ✅ Generación de reporte funciona")
                    self.tests_exitosos += 1
                else:
                    print("  ❌ Generación de reporte incorrecta")
                    self.errores.append("Reporte de progreso no funcional")
            else:
                print("  ❌ Método generar_reporte_progreso no disponible")
                self.errores.append("Método generar_reporte_progreso faltante")
            self.tests_ejecutados += 1
            
            return len(self.errores) == 0
            
        except Exception as e:
            print(f"❌ Error en tests de integración: {str(e)}")
            self.errores.append(f"Error en tests de integración: {str(e)}")
            return False
    
    def generar_reporte_final(self) -> Dict[str, Any]:
        """Generar reporte completo de verificación"""
        porcentaje_completitud = (self.tests_exitosos / self.tests_ejecutados * 100) if self.tests_ejecutados > 0 else 0
        
        # Determinar estado general
        if len(self.errores) == 0:
            estado = "COMPLETADO"
            emoji = "🎉"
        elif porcentaje_completitud >= 80:
            estado = "CASI COMPLETO"
            emoji = "⚠️"
        else:
            estado = "INCOMPLETO" 
            emoji = "❌"
        
        reporte = {
            "modulo": "05-git-basico",
            "estado": estado,
            "fecha_verificacion": datetime.now().isoformat(),
            "tests_ejecutados": self.tests_ejecutados,
            "tests_exitosos": self.tests_exitosos,
            "porcentaje_completitud": round(porcentaje_completitud, 1),
            "componentes_verificados": self.componentes_verificados,
            "errores": self.errores,
            "advertencias": self.advertencias,
            "recomendaciones": self._generar_recomendaciones()
        }
        
        return reporte
    
    def _generar_recomendaciones(self) -> List[str]:
        """Generar recomendaciones basadas en los resultados"""
        recomendaciones = []
        
        if "Git no disponible" in str(self.advertencias):
            recomendaciones.append("Instalar Git desde https://git-scm.com para ejercicios completos")
        
        if len(self.errores) > 0:
            recomendaciones.append("Revisar y corregir errores antes de usar el módulo")
        
        if len(self.advertencias) > 3:
            recomendaciones.append("Revisar advertencias para mejor experiencia de aprendizaje")
        
        if not recomendaciones:
            recomendaciones.append("Módulo listo para usar - ¡Comienza con los ejercicios!")
        
        return recomendaciones
    
    def imprimir_reporte_final(self, reporte: Dict[str, Any]):
        """Imprimir reporte final formateado"""
        print("\n" + "="*60)
        print("📊 REPORTE FINAL DE VERIFICACIÓN")
        print("="*60)
        
        estado_emoji = "🎉" if reporte["estado"] == "COMPLETADO" else "⚠️" if reporte["estado"] == "CASI COMPLETO" else "❌"
        
        print(f"📁 Módulo: {reporte['modulo']}")
        print(f"📅 Fecha verificación: {datetime.fromisoformat(reporte['fecha_verificacion']).strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🧪 Tests ejecutados: {reporte['tests_ejecutados']}/{reporte['tests_ejecutados']}")
        print()
        
        print(f"{estado_emoji} {reporte['estado']}")
        if reporte["estado"] == "COMPLETADO":
            print("✅ Todos los componentes verificados")
        
        # Mostrar errores si existen
        if reporte["errores"]:
            print(f"\n❌ ERRORES ENCONTRADOS:")
            for error in reporte["errores"]:
                print(f"  • {error}")
        
        # Mostrar advertencias si existen
        if reporte["advertencias"]:
            print(f"\n⚠️  ADVERTENCIAS:")
            for advertencia in reporte["advertencias"]:
                print(f"  ⚠️  {advertencia}")
        
        # Componentes verificados
        print(f"\n📋 COMPONENTES DEL MÓDULO:")
        for componente in reporte["componentes_verificados"]:
            print(f"  ✅ {componente}")
        
        # Git disponibilidad
        git_disponible = not any("Git" in str(adv) for adv in reporte["advertencias"])
        git_status = "✅" if git_disponible else "⚠️"
        print(f"\n🔧 HERRAMIENTAS REQUERIDAS:")
        print(f"  {git_status} Git (necesario para ejercicios completos)")
        
        print(f"\n📊 COMPLETITUD: {reporte['tests_exitosos']}/{reporte['tests_ejecutados']} ({reporte['porcentaje_completitud']}%)")
        
        # Recomendaciones
        if reporte["recomendaciones"]:
            print(f"\n💡 RECOMENDACIONES:")
            for rec in reporte["recomendaciones"]:
                print(f"  💡 {rec}")
    
    def guardar_reporte(self, reporte: Dict[str, Any]):
        """Guardar reporte en archivo JSON"""
        ruta_reporte = self.directorio_modulo / "reporte_verificacion.json"
        
        try:
            with open(ruta_reporte, 'w', encoding='utf-8') as f:
                json.dump(reporte, f, indent=2, ensure_ascii=False)
            print(f"\n💾 Reporte guardado en: {ruta_reporte}")
        except Exception as e:
            print(f"❌ Error guardando reporte: {str(e)}")
    
    def ejecutar_verificacion_completa(self) -> Dict[str, Any]:
        """Ejecutar verificación completa del módulo"""
        self.imprimir_header()
        
        # Ejecutar todas las verificaciones
        self.verificar_estructura_modulo()
        self.verificar_contenido_archivos() 
        self.verificar_sintaxis_python()
        self.verificar_funcionalidad_basica()
        self.verificar_git_disponible()
        self.ejecutar_tests_integracion()
        
        # Generar y mostrar reporte
        reporte = self.generar_reporte_final()
        self.imprimir_reporte_final(reporte)
        self.guardar_reporte(reporte)
        
        print("\n" + "="*60)
        
        return reporte


def main():
    """Función principal del verificador"""
    verificador = VerificadorGit()
    reporte = verificador.ejecutar_verificacion_completa()
    
    # Código de salida basado en el estado
    if reporte["estado"] == "COMPLETADO":
        sys.exit(0)
    elif reporte["estado"] == "CASI COMPLETO":
        sys.exit(1)
    else:
        sys.exit(2)


if __name__ == "__main__":
    main()