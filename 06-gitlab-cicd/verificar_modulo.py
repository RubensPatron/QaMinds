#!/usr/bin/env python3
"""
Sistema de Verificación - Módulo 6: GitLab CI/CD
Verifica que todos los componentes del módulo estén funcionando correctamente
"""

import sys
import subprocess
import tempfile
import shutil
from pathlib import Path
from datetime import datetime
import importlib.util


class VerificadorModulo06:
    """Verificador completo del Módulo 6: GitLab CI/CD"""
    
    def __init__(self):
        self.errores = []
        self.advertencias = []
        self.verificaciones_exitosas = 0
        self.verificaciones_totales = 0
        self.modulo_dir = Path(__file__).parent
        self.workspace_temporal = None
    
    def log_verificacion(self, nombre: str, exitosa: bool, mensaje: str = ""):
        """Registrar resultado de verificación"""
        self.verificaciones_totales += 1
        
        if exitosa:
            self.verificaciones_exitosas += 1
            print(f"✅ {nombre}")
            if mensaje:
                print(f"   💡 {mensaje}")
        else:
            self.errores.append(f"{nombre}: {mensaje}")
            print(f"❌ {nombre}")
            if mensaje:
                print(f"   ⚠️ {mensaje}")
    
    def verificar_archivos_obligatorios(self):
        """Verificar que existan todos los archivos obligatorios"""
        print("🔍 Verificando archivos obligatorios...")
        
        archivos_obligatorios = [
            "README.md",
            "ejercicios_gitlab_ci.py",
            "ejemplos/pipeline-basico.yml",
            "ejemplos/docker-pipeline.yml",
            "ejemplos/multi-environment.yml"
        ]
        
        for archivo in archivos_obligatorios:
            archivo_path = self.modulo_dir / archivo
            existe = archivo_path.exists()
            self.log_verificacion(
                f"Archivo {archivo}",
                existe,
                f"Ubicación: {archivo_path}" if existe else f"No encontrado en {archivo_path}"
            )
    
    def verificar_estructura_modulo(self):
        """Verificar estructura correcta del módulo"""
        print("\n🔍 Verificando estructura del módulo...")
        
        directorios_esperados = [
            "ejemplos",
            "templates",
            "docs"
        ]
        
        for directorio in directorios_esperados:
            dir_path = self.modulo_dir / directorio
            existe = dir_path.exists() and dir_path.is_dir()
            self.log_verificacion(
                f"Directorio {directorio}/",
                existe,
                f"Contiene {len(list(dir_path.glob('*'))) if existe else 0} archivos"
            )
    
    def verificar_contenido_readme(self):
        """Verificar contenido del README"""
        print("\n🔍 Verificando contenido del README...")
        
        readme_path = self.modulo_dir / "README.md"
        
        if not readme_path.exists():
            self.log_verificacion("README.md existe", False, "Archivo no encontrado")
            return
        
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            secciones_esperadas = [
                "# Módulo 6: GitLab CI/CD",
                "## Objetivos",
                "## Contenido",
                "## Ejercicios",
                "## Ejemplos",
                "Pipeline",
                "Docker",
                "CI/CD"
            ]
            
            for seccion in secciones_esperadas:
                tiene_seccion = seccion in contenido
                self.log_verificacion(
                    f"README contiene '{seccion}'",
                    tiene_seccion,
                    "Sección encontrada" if tiene_seccion else "Sección faltante"
                )
                
            # Verificar longitud mínima
            longitud_minima = 2000
            self.log_verificacion(
                f"README tiene contenido suficiente (>{longitud_minima} chars)",
                len(contenido) > longitud_minima,
                f"Longitud actual: {len(contenido)} caracteres"
            )
                
        except Exception as e:
            self.log_verificacion("Lectura del README", False, f"Error: {str(e)}")
    
    def verificar_modulo_ejercicios(self):
        """Verificar módulo de ejercicios"""
        print("\n🔍 Verificando módulo de ejercicios...")
        
        ejercicios_path = self.modulo_dir / "ejercicios_gitlab_ci.py"
        
        if not ejercicios_path.exists():
            self.log_verificacion("ejercicios_gitlab_ci.py existe", False, "Archivo no encontrado")
            return
        
        try:
            # Importar el módulo
            spec = importlib.util.spec_from_file_location("ejercicios_gitlab_ci", ejercicios_path)
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            # Verificar clases principales
            clases_esperadas = ["EjerciciosGitLabCI", "SimuladorGitLabCI"]
            
            for clase in clases_esperadas:
                tiene_clase = hasattr(modulo, clase)
                self.log_verificacion(
                    f"Clase {clase} definida",
                    tiene_clase,
                    "Clase disponible" if tiene_clase else "Clase no encontrada"
                )
            
            # Verificar métodos de ejercicios
            if hasattr(modulo, 'EjerciciosGitLabCI'):
                ejercicios_clase = getattr(modulo, 'EjerciciosGitLabCI')
                ejercicios_obj = ejercicios_clase()
                
                metodos_ejercicios = [
                    "ejercicio_01",
                    "ejercicio_02", 
                    "ejercicio_03",
                    "ejercicio_04",
                    "ejercicio_05",
                    "ejercicio_06",
                    "ejercicio_07",
                    "ejercicio_08"
                ]
                
                for metodo in metodos_ejercicios:
                    tiene_metodo = hasattr(ejercicios_obj, metodo)
                    self.log_verificacion(
                        f"Método {metodo}()",
                        tiene_metodo,
                        "Método disponible" if tiene_metodo else "Método no implementado"
                    )
                
                # Verificar funcionalidad básica
                try:
                    # Test básico de inicialización
                    workspace = ejercicios_obj.simulador.crear_workspace_temporal()
                    self.log_verificacion(
                        "Creación de workspace temporal",
                        workspace is not None,
                        f"Workspace: {workspace}" if workspace else "Error en creación"
                    )
                    
                    # Verificar herramientas
                    herramientas = ejercicios_obj.simulador.verificar_herramientas_disponibles()
                    self.log_verificacion(
                        "Verificación de herramientas",
                        isinstance(herramientas, dict),
                        f"Herramientas detectadas: {list(herramientas.keys())}"
                    )
                    
                    # Limpiar workspace temporal
                    if workspace:
                        ejercicios_obj.limpiar_workspace()
                    
                except Exception as e:
                    self.log_verificacion("Test funcional básico", False, f"Error: {str(e)}")
            
        except Exception as e:
            self.log_verificacion("Importación del módulo", False, f"Error: {str(e)}")
    
    def verificar_ejercicio_completo(self):
        """Verificar ejecución completa de un ejercicio"""
        print("\n🔍 Verificando ejecución de ejercicio...")
        
        try:
            # Importar y crear instancia
            ejercicios_path = self.modulo_dir / "ejercicios_gitlab_ci.py"
            spec = importlib.util.spec_from_file_location("ejercicios_gitlab_ci", ejercicios_path)
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            ejercicios = modulo.EjerciciosGitLabCI()
            
            # Ejecutar ejercicio 1
            resultado = ejercicios.ejercicio_01()
            
            self.log_verificacion(
                "Ejecución del ejercicio 1",
                resultado is True,
                "Ejercicio completado exitosamente" if resultado else "Ejercicio falló"
            )
            
            # Verificar archivos generados
            if ejercicios.simulador.proyecto_dir and ejercicios.simulador.proyecto_dir.exists():
                archivos_generados = [
                    "src/app.py",
                    "tests/test_app.py",
                    ".gitlab-ci.yml",
                    "requirements.txt"
                ]
                
                for archivo in archivos_generados:
                    archivo_path = ejercicios.simulador.proyecto_dir / archivo
                    existe = archivo_path.exists()
                    self.log_verificacion(
                        f"Archivo generado: {archivo}",
                        existe,
                        f"Tamaño: {archivo_path.stat().st_size if existe else 0} bytes"
                    )
            
            # Limpiar
            ejercicios.limpiar_workspace()
            
        except Exception as e:
            self.log_verificacion("Ejecución completa de ejercicio", False, f"Error: {str(e)}")
    
    def verificar_ejemplos_gitlab_ci(self):
        """Verificar ejemplos de configuración GitLab CI"""
        print("\n🔍 Verificando ejemplos de GitLab CI...")
        
        ejemplos_dir = self.modulo_dir / "ejemplos"
        
        archivos_ejemplo = [
            "pipeline-basico.yml",
            "docker-pipeline.yml", 
            "multi-environment.yml",
            "security-pipeline.yml"
        ]
        
        for archivo in archivos_ejemplo:
            archivo_path = ejemplos_dir / archivo
            existe = archivo_path.exists()
            
            if existe:
                try:
                    with open(archivo_path, 'r', encoding='utf-8') as f:
                        contenido = f.read()
                    
                    # Verificar contenido YAML válido
                    import yaml
                    try:
                        config = yaml.safe_load(contenido)
                        es_yaml_valido = isinstance(config, dict)
                    except:
                        es_yaml_valido = False
                    
                    self.log_verificacion(
                        f"Ejemplo {archivo} es YAML válido",
                        es_yaml_valido,
                        f"Stages: {config.get('stages', []) if es_yaml_valido else 'N/A'}"
                    )
                    
                except Exception as e:
                    self.log_verificacion(f"Lectura de {archivo}", False, f"Error: {str(e)}")
            else:
                self.log_verificacion(f"Ejemplo {archivo}", False, "Archivo no encontrado")
    
    def verificar_documentacion_adicional(self):
        """Verificar documentación adicional"""
        print("\n🔍 Verificando documentación adicional...")
        
        docs_dir = self.modulo_dir / "docs"
        
        if docs_dir.exists():
            archivos_docs = list(docs_dir.glob("*.md"))
            self.log_verificacion(
                "Documentación adicional",
                len(archivos_docs) > 0,
                f"Encontrados {len(archivos_docs)} archivos de documentación"
            )
        else:
            self.log_verificacion(
                "Directorio docs/",
                False,
                "Directorio de documentación no encontrado"
            )
    
    def verificar_dependencias_python(self):
        """Verificar que las dependencias Python estén disponibles"""
        print("\n🔍 Verificando dependencias Python...")
        
        dependencias = ["yaml", "pathlib"]  # Dependencias básicas del ejercicio
        
        for dependencia in dependencias:
            try:
                __import__(dependencia)
                disponible = True
            except ImportError:
                disponible = False
            
            self.log_verificacion(
                f"Dependencia {dependencia}",
                disponible,
                "Disponible" if disponible else "No disponible - usar: pip install PyYAML"
            )
    
    def generar_reporte_final(self):
        """Generar reporte final de verificación"""
        print("\n" + "="*70)
        print("📊 REPORTE FINAL DE VERIFICACIÓN - MÓDULO 6")
        print("="*70)
        
        porcentaje_exito = (self.verificaciones_exitosas / self.verificaciones_totales) * 100
        
        print(f"✅ Verificaciones exitosas: {self.verificaciones_exitosas}/{self.verificaciones_totales}")
        print(f"📊 Porcentaje de éxito: {porcentaje_exito:.1f}%")
        
        if self.errores:
            print(f"\n❌ Errores encontrados ({len(self.errores)}):")
            for i, error in enumerate(self.errores, 1):
                print(f"   {i}. {error}")
        
        if self.advertencias:
            print(f"\n⚠️ Advertencias ({len(self.advertencias)}):")
            for i, advertencia in enumerate(self.advertencias, 1):
                print(f"   {i}. {advertencia}")
        
        print(f"\n📅 Verificación completada: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Determinar estado del módulo
        if porcentaje_exito >= 95:
            estado = "🟢 COMPLETADO"
            print(f"\n🎉 ¡MÓDULO 6 COMPLETAMENTE VERIFICADO! {estado}")
        elif porcentaje_exito >= 80:
            estado = "🟡 CASI COMPLETO"
            print(f"\n👍 Módulo 6 casi completo. {estado}")
        else:
            estado = "🔴 INCOMPLETO"
            print(f"\n🚨 Módulo 6 requiere más trabajo. {estado}")
        
        return {
            "modulo": "06-gitlab-cicd",
            "verificaciones_exitosas": self.verificaciones_exitosas,
            "verificaciones_totales": self.verificaciones_totales,
            "porcentaje_exito": porcentaje_exito,
            "estado": estado,
            "errores": self.errores,
            "advertencias": self.advertencias,
            "timestamp": datetime.now().isoformat()
        }
    
    def ejecutar_verificacion_completa(self):
        """Ejecutar verificación completa del módulo"""
        print("🚀 INICIANDO VERIFICACIÓN COMPLETA DEL MÓDULO 6")
        print("="*70)
        
        # Ejecutar todas las verificaciones
        self.verificar_archivos_obligatorios()
        self.verificar_estructura_modulo()
        self.verificar_contenido_readme()
        self.verificar_modulo_ejercicios()
        self.verificar_ejercicio_completo()
        self.verificar_ejemplos_gitlab_ci()
        self.verificar_documentacion_adicional()
        self.verificar_dependencias_python()
        
        # Generar reporte final
        return self.generar_reporte_final()


def main():
    """Función principal de verificación"""
    verificador = VerificadorModulo06()
    
    try:
        reporte = verificador.ejecutar_verificacion_completa()
        
        # Retornar código de salida apropiado
        if reporte["porcentaje_exito"] >= 95:
            sys.exit(0)  # Éxito completo
        elif reporte["porcentaje_exito"] >= 80:
            sys.exit(1)  # Casi completo pero con issues
        else:
            sys.exit(2)  # Incompleto
            
    except KeyboardInterrupt:
        print("\n❌ Verificación interrumpida por el usuario")
        sys.exit(130)
    except Exception as e:
        print(f"\n❌ Error durante la verificación: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()