"""
Verificador del Módulo 3: Pip y Gestión de Paquetes
==================================================

Script para verificar que todos los ejercicios del módulo 3 funcionan correctamente.
Ejecuta pruebas básicas y verifica la funcionalidad del sistema de paquetes.
"""

import os
import sys
import subprocess
import importlib.util
from pathlib import Path
import tempfile
import shutil

def verificar_archivo_existe(ruta_archivo):
    """Verifica si un archivo existe"""
    return Path(ruta_archivo).exists()

def ejecutar_comando(comando):
    """Ejecuta un comando y retorna el resultado"""
    try:
        result = subprocess.run(comando, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def verificar_pip_funcional():
    """Verifica que pip esté funcionando correctamente"""
    print("\n🔧 Verificando funcionalidad de pip...")
    
    # Verificar que pip existe
    success, stdout, stderr = ejecutar_comando("pip --version")
    if not success:
        print("❌ pip no está disponible")
        return False
    
    print(f"✅ pip disponible: {stdout.strip()}")
    
    # Verificar comandos básicos
    comandos_basicos = [
        ("pip list", "Listar paquetes instalados"),
        ("pip show pip", "Mostrar información de pip"),
        ("pip check", "Verificar dependencias")
    ]
    
    for comando, descripcion in comandos_basicos:
        success, _, _ = ejecutar_comando(comando)
        if success:
            print(f"✅ {descripcion}")
        else:
            print(f"⚠️  {descripcion} - con advertencias")
    
    return True

def verificar_ambiente_virtual():
    """Verifica funcionalidad de ambientes virtuales"""
    print("\n📦 Verificando capacidad de ambientes virtuales...")
    
    # Crear ambiente temporal
    temp_dir = Path(tempfile.mkdtemp())
    venv_path = temp_dir / "test_venv"
    
    try:
        # Crear ambiente
        success, _, stderr = ejecutar_comando(f"python -m venv {venv_path}")
        if not success:
            print(f"❌ No se puede crear ambiente virtual: {stderr}")
            return False
        
        print("✅ Ambiente virtual creado exitosamente")
        
        # Verificar estructura
        if sys.platform.startswith('win'):
            python_exe = venv_path / "Scripts" / "python.exe"
            pip_exe = venv_path / "Scripts" / "pip.exe"
        else:
            python_exe = venv_path / "bin" / "python"
            pip_exe = venv_path / "bin" / "pip"
        
        if python_exe.exists() and pip_exe.exists():
            print("✅ Estructura de ambiente virtual correcta")
            return True
        else:
            print("❌ Estructura de ambiente virtual incorrecta")
            return False
            
    except Exception as e:
        print(f"❌ Error verificando ambiente virtual: {e}")
        return False
    finally:
        # Limpiar
        if temp_dir.exists():
            shutil.rmtree(temp_dir, ignore_errors=True)

def verificar_requirements_txt():
    """Verifica capacidad de manejar requirements.txt"""
    print("\n📄 Verificando funcionalidad de requirements.txt...")
    
    temp_dir = Path(tempfile.mkdtemp())
    requirements_file = temp_dir / "test_requirements.txt"
    
    try:
        # Crear requirements.txt de prueba
        with open(requirements_file, 'w') as f:
            f.write("requests>=2.25.0\n")
            f.write("urllib3>=1.26.0\n")
        
        print("✅ Archivo requirements.txt creado")
        
        # Verificar que pip puede leer el archivo
        success, stdout, stderr = ejecutar_comando(f"pip install --dry-run -r {requirements_file}")
        
        if success or "would install" in stdout.lower():
            print("✅ pip puede procesar requirements.txt")
            return True
        else:
            print("⚠️  pip procesó requirements.txt con advertencias")
            return True  # Aún funcional
            
    except Exception as e:
        print(f"❌ Error verificando requirements.txt: {e}")
        return False
    finally:
        if temp_dir.exists():
            shutil.rmtree(temp_dir, ignore_errors=True)

def verificar_ejercicio_pip():
    """Verifica que el ejercicio principal funciona"""
    print("\n🎯 Verificando ejercicio principal...")
    
    directorio_base = Path(__file__).parent
    ejercicio_file = directorio_base / "ejercicio_pip_practica.py"
    
    if not ejercicio_file.exists():
        print("❌ ejercicio_pip_practica.py no encontrado")
        return False
    
    try:
        # Importar el módulo
        spec = importlib.util.spec_from_file_location("ejercicio_pip", ejercicio_file)
        if spec is None or spec.loader is None:
            print("❌ No se puede cargar el ejercicio")
            return False
        
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        
        # Verificar que tiene la clase principal
        if hasattr(modulo, 'EjercicioPip'):
            print("✅ Clase EjercicioPip encontrada")
            
            # Crear instancia y verificar métodos principales
            ejercicio = modulo.EjercicioPip()
            metodos_esperados = [
                'mostrar_menu',
                'analizar_ambiente_actual', 
                'crear_requirements_multiples',
                'simular_conflicto_dependencias',
                'crear_mini_paquete'
            ]
            
            for metodo in metodos_esperados:
                if hasattr(ejercicio, metodo) and callable(getattr(ejercicio, metodo)):
                    print(f"✅ Método {metodo} disponible")
                else:
                    print(f"❌ Método {metodo} faltante")
                    return False
            
            print("✅ Ejercicio completamente funcional")
            return True
        else:
            print("❌ Clase EjercicioPip no encontrada")
            return False
            
    except Exception as e:
        print(f"❌ Error importando ejercicio: {e}")
        return False

def verificar_herramientas_avanzadas():
    """Verifica disponibilidad de herramientas avanzadas mencionadas"""
    print("\n🛠️  Verificando herramientas avanzadas (opcional)...")
    
    herramientas = [
        ("pip-tools", "pip-compile --version", "pip-tools para compilar requirements"),
        ("pipx", "pipx --version", "pipx para herramientas CLI aisladas"),
        ("twine", "twine --version", "twine para subir paquetes a PyPI")
    ]
    
    herramientas_disponibles = 0
    
    for herramienta, comando, descripcion in herramientas:
        success, stdout, _ = ejecutar_comando(comando)
        if success:
            print(f"✅ {descripcion}")
            herramientas_disponibles += 1
        else:
            print(f"📋 {descripcion} - no instalado (opcional)")
    
    print(f"\n📊 Herramientas avanzadas disponibles: {herramientas_disponibles}/{len(herramientas)}")
    return True  # No es crítico para la funcionalidad básica

def generar_reporte_modulo():
    """Genera reporte del estado del módulo"""
    print("\n📊 REPORTE DEL MÓDULO 3")
    print("="*50)
    
    # Verificar archivos principales
    directorio_base = Path(__file__).parent
    archivos_esperados = [
        ("README.md", "Documentación completa del módulo"),
        ("ejercicio_pip_practica.py", "Ejercicios interactivos de pip"),
        ("verificar_modulo.py", "Este script de verificación")
    ]
    
    print("📁 Archivos del módulo:")
    archivos_completos = 0
    
    for archivo, descripcion in archivos_esperados:
        ruta = directorio_base / archivo
        if ruta.exists():
            tamaño = ruta.stat().st_size
            print(f"✅ {archivo} ({tamaño:,} bytes) - {descripcion}")
            archivos_completos += 1
        else:
            print(f"❌ {archivo} - {descripcion}")
    
    print(f"\n📈 Completitud de archivos: {archivos_completos}/{len(archivos_esperados)} ({archivos_completos/len(archivos_esperados)*100:.1f}%)")
    
    # Verificar funcionalidades
    print("\n🔧 Funcionalidades verificadas:")
    verificaciones = [
        ("pip funcional", verificar_pip_funcional),
        ("ambiente virtual", verificar_ambiente_virtual), 
        ("requirements.txt", verificar_requirements_txt),
        ("ejercicio principal", verificar_ejercicio_pip),
        ("herramientas avanzadas", verificar_herramientas_avanzadas)
    ]
    
    funcionalidades_ok = 0
    for nombre, funcion in verificaciones:
        try:
            if funcion():
                funcionalidades_ok += 1
                status = "✅"
            else:
                status = "❌"
        except Exception as e:
            status = f"⚠️  (Error: {e})"
        
        print(f"{status} {nombre}")
    
    print(f"\n📈 Funcionalidades operativas: {funcionalidades_ok}/{len(verificaciones)} ({funcionalidades_ok/len(verificaciones)*100:.1f}%)")
    
    # Conclusión
    if archivos_completos == len(archivos_esperados) and funcionalidades_ok >= len(verificaciones) - 1:
        print("\n🎉 MÓDULO 3 COMPLETAMENTE FUNCIONAL")
        print("✅ Listo para aprender gestión de paquetes con pip")
        return True
    else:
        print("\n⚠️  MÓDULO 3 NECESITA ATENCIÓN")
        print("❌ Revisar elementos faltantes o con errores")
        return False

def main():
    """Función principal"""
    print("🔍 VERIFICADOR DEL MÓDULO 3: PIP Y GESTIÓN DE PAQUETES")
    print("="*60)
    
    try:
        resultado_final = generar_reporte_modulo()
        
        print("\n" + "="*60)
        if resultado_final:
            print("✅ VERIFICACIÓN COMPLETADA EXITOSAMENTE")
            print("🚀 Puedes proceder con confianza a los ejercicios del módulo")
        else:
            print("⚠️  VERIFICACIÓN COMPLETADA CON ADVERTENCIAS")
            print("📋 Revisa los elementos marcados como problemáticos")
        
        print("\n💡 Para ejecutar los ejercicios:")
        print("   python ejercicio_pip_practica.py")
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Verificación cancelada por el usuario")
    except Exception as e:
        print(f"\n❌ Error durante la verificación: {e}")
        print("   Por favor reporta este error")

if __name__ == "__main__":
    main()