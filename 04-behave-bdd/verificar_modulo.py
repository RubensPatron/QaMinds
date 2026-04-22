#!/usr/bin/env python3
"""
Sistema de Verificación - Módulo 4: Behave BDD
===========================================

Verifica la completitud y funcionalidad del módulo de Behave BDD.
Incluye testing de datos driven, scenario outline, y reportes.

Autor: Sistema de Verificación Automático  
Módulo: 04-behave-bdd
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Tuple, Any
from datetime import datetime
import re


class VerificadorModuloBehave:
    """Sistema completo de verificación para el módulo Behave BDD"""
    
    def __init__(self):
        self.modulo_path = Path(__file__).parent
        self.errores = []
        self.warnings = []
        self.tests_passed = 0
        self.tests_total = 0
        
    def ejecutar_verificacion_completa(self) -> bool:
        """Ejecuta toda la suite de verificación"""
        
        print("🔍 VERIFICADOR MÓDULO 4: BEHAVE BDD")
        print("=" * 50)
        
        try:
            # 1. Verificación de estructura
            print("\n📁 Verificando estructura del módulo...")
            if not self._verificar_estructura_archivos():
                return False
            
            # 2. Verificación de contenido  
            print("\n📄 Verificando contenido de archivos...")
            if not self._verificar_contenido_archivos():
                return False
            
            # 3. Verificación de sintaxis Python
            print("\n🐍 Verificando sintaxis Python...")
            if not self._verificar_sintaxis_python():
                return False
            
            # 4. Verificación de features Gherkin
            print("\n🥒 Verificando sintaxis Gherkin...")
            if not self._verificar_sintaxis_gherkin():
                return False
            
            # 5. Verificación de funcionalidad
            print("\n⚙️  Verificando funcionalidad...")
            if not self._verificar_funcionalidad():
                return False
            
            # 6. Verificación de dependencias
            print("\n📦 Verificando dependencias...")
            if not self._verificar_dependencias():
                return False
                
            # 7. Test de integración
            print("\n🔗 Ejecutando tests de integración...")
            if not self._ejecutar_tests_integracion():
                return False
            
            # 8. Generar reporte final
            self._generar_reporte_final()
            
            return len(self.errores) == 0
            
        except Exception as e:
            self.errores.append(f"Error crítico en verificación: {e}")
            return False
    
    def _verificar_estructura_archivos(self) -> bool:
        """Verifica que existan todos los archivos requeridos"""
        
        archivos_requeridos = {
            'README.md': 'Tutorial completo de Behave BDD',
            'ejercicio_data_driven.py': 'Sistema de data driven testing',
            'features/calculadora.feature': 'Feature de calculadora con ejemplos',
            'features/environment.py': 'Configuración de environment para Behave',
            'features/steps/calculadora_steps.py': 'Step definitions para calculadora'
        }
        
        success = True
        
        for archivo, descripcion in archivos_requeridos.items():
            archivo_path = self.modulo_path / archivo
            
            if not archivo_path.exists():
                self.errores.append(f"❌ Archivo faltante: {archivo} ({descripcion})")
                success = False
            else:
                # Verificar que no esté vacío
                if archivo_path.stat().st_size < 10:  # Menos de 10 bytes
                    self.errores.append(f"⚠️  Archivo muy pequeño: {archivo}")
                    success = False
                else:
                    print(f"✅ {archivo}")
        
        # Verificar directorio steps
        steps_dir = self.modulo_path / 'features' / 'steps'
        if not steps_dir.exists():
            self.errores.append("❌ Directorio 'features/steps/' no existe")
            success = False
        
        # Verificar __init__.py en steps (opcional pero recomendado)
        init_file = steps_dir / '__init__.py'
        if not init_file.exists():
            self.warnings.append("⚠️  Archivo '__init__.py' faltante en steps/")
        
        return success
    
    def _verificar_contenido_archivos(self) -> bool:
        """Verifica el contenido de los archivos principales"""
        
        success = True
        
        # Verificar README.md
        readme_path = self.modulo_path / 'README.md'
        if readme_path.exists():
            content = readme_path.read_text(encoding='utf-8')
            
            conceptos_requeridos = [
                'BDD', 'Behavior Driven Development', 'Gherkin',
                'Scenario Outline', 'Examples', 'Data Driven Testing',
                'behave', 'step definitions'
            ]
            
            for concepto in conceptos_requeridos:
                if concepto.lower() not in content.lower():
                    self.warnings.append(f"⚠️  Concepto '{concepto}' no encontrado en README")
            
            # Verificar longitud mínima
            if len(content) < 3000:
                self.warnings.append("⚠️  README.md parece incompleto (< 3000 caracteres)")
            
            print("✅ README.md verificado")
        
        # Verificar ejercicio_data_driven.py
        ejercicio_path = self.modulo_path / 'ejercicio_data_driven.py'
        if ejercicio_path.exists():
            content = ejercicio_path.read_text(encoding='utf-8')
            
            # Verificar elementos clave
            elementos_requeridos = [
                'class DataDrivenTestSystem', 'def main()', 'if __name__',
                'crear_feature_ecommerce', 'crear_step_definitions', 
                'crear_environment_py', 'crear_datos_prueba'
            ]
            
            for elemento in elementos_requeridos:
                if elemento not in content:
                    self.errores.append(f"❌ Elemento faltante en ejercicio: {elemento}")
                    success = False
            
            print("✅ ejercicio_data_driven.py verificado")
        
        # Verificar feature de calculadora
        feature_path = self.modulo_path / 'features' / 'calculadora.feature'
        if feature_path.exists():
            content = feature_path.read_text(encoding='utf-8')
            
            # Verificar elementos Gherkin
            elementos_gherkin = [
                'Feature:', 'Scenario:', 'Given', 'When', 'Then',
                'Scenario Outline:', 'Examples:'
            ]
            
            for elemento in elementos_gherkin:
                if elemento not in content:
                    self.errores.append(f"❌ Elemento Gherkin faltante: {elemento}")
                    success = False
            
            print("✅ calculadora.feature verificado")
        
        return success
    
    def _verificar_sintaxis_python(self) -> bool:
        """Verifica que los archivos Python tengan sintaxis correcta"""
        
        archivos_python = [
            'ejercicio_data_driven.py',
            'features/environment.py',
            'features/steps/calculadora_steps.py'
        ]
        
        success = True
        
        for archivo in archivos_python:
            archivo_path = self.modulo_path / archivo
            
            if not archivo_path.exists():
                continue
                
            try:
                with open(archivo_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Compilar para verificar sintaxis
                compile(content, archivo_path, 'exec')
                print(f"✅ Sintaxis Python válida: {archivo}")
                
            except SyntaxError as e:
                self.errores.append(f"❌ Error de sintaxis en {archivo}: {e}")
                success = False
            except Exception as e:
                self.warnings.append(f"⚠️  No se pudo verificar {archivo}: {e}")
        
        return success
    
    def _verificar_sintaxis_gherkin(self) -> bool:
        """Verifica la sintaxis de los archivos .feature"""
        
        feature_files = list((self.modulo_path / 'features').glob('*.feature'))
        
        if not feature_files:
            self.errores.append("❌ No se encontraron archivos .feature")
            return False
        
        success = True
        
        for feature_file in feature_files:
            try:
                content = feature_file.read_text(encoding='utf-8')
                
                # Verificaciones básicas de Gherkin
                lines = content.split('\n')
                
                # Debe empezar con Feature:
                feature_found = False
                for line in lines:
                    if line.strip().startswith('Feature:'):
                        feature_found = True
                        break
                
                if not feature_found:
                    self.errores.append(f"❌ No se encontró 'Feature:' en {feature_file.name}")
                    success = False
                    continue
                
                # Verificar estructura básica
                scenario_count = len([l for l in lines if l.strip().startswith('Scenario')])
                step_count = len([l for l in lines if l.strip().startswith(('Given', 'When', 'Then', 'And'))])
                
                if scenario_count == 0:
                    self.warnings.append(f"⚠️  No se encontraron scenarios en {feature_file.name}")
                
                if step_count == 0:
                    self.errores.append(f"❌ No se encontraron steps en {feature_file.name}")
                    success = False
                
                print(f"✅ {feature_file.name}: {scenario_count} scenarios, {step_count} steps")
                
            except Exception as e:
                self.errores.append(f"❌ Error leyendo {feature_file.name}: {e}")
                success = False
        
        return success
    
    def _verificar_funcionalidad(self) -> bool:
        """Verifica la funcionalidad básica importando módulos"""
        
        success = True
        
        # Crear mock para behave si no está disponible
        self._setup_behave_mock()
        
        # Test de importación de ejercicio_data_driven
        try:
            import importlib.util
            
            ejercicio_path = self.modulo_path / 'ejercicio_data_driven.py'
            
            spec = importlib.util.spec_from_file_location("ejercicio_data_driven", ejercicio_path)
            ejercicio_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ejercicio_module)
            
            # Verificar que exista la clase principal
            if hasattr(ejercicio_module, 'DataDrivenTestSystem'):
                sistema = ejercicio_module.DataDrivenTestSystem()
                print("✅ DataDrivenTestSystem instanciado correctamente")
            else:
                self.errores.append("❌ Clase DataDrivenTestSystem no encontrada")
                success = False
                
        except Exception as e:
            self.warnings.append(f"⚠️  No se pudo verificar ejercicio_data_driven (dependencias faltantes): {e}")
        
        # Test de step definitions
        try:
            steps_path = self.modulo_path / 'features' / 'steps' / 'calculadora_steps.py'
            
            spec = importlib.util.spec_from_file_location("calculadora_steps", steps_path)
            steps_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(steps_module)
            
            # Verificar que exista la clase Calculadora
            if hasattr(steps_module, 'Calculadora'):
                calc = steps_module.Calculadora()
                
                # Test básico de funcionalidad
                resultado = calc.sumar(2, 3)
                if resultado == 5:
                    print("✅ Calculadora funciona correctamente")
                else:
                    self.errores.append(f"❌ Error en calculadora: 2+3 = {resultado}")
                    success = False
            else:
                self.errores.append("❌ Clase Calculadora no encontrada en steps")
                success = False
                
        except Exception as e:
            self.errores.append(f"❌ Error importando calculadora_steps: {e}")
            success = False
        
        return success
    
    def _setup_behave_mock(self):
        """Configura mock de behave si no está disponible"""
        try:
            import behave
        except ImportError:
            # Crear mock module para behave
            import sys
            
            class MockModule:
                def given(self, step_text):
                    def decorator(func):
                        return func
                    return decorator
                
                def when(self, step_text):
                    def decorator(func):
                        return func
                    return decorator
                
                def then(self, step_text):
                    def decorator(func):
                        return func
                    return decorator
            
            sys.modules['behave'] = MockModule()
            self.warnings.append("⚠️  Behave no instalado, usando mock para verificación")
    
    def _verificar_dependencias(self) -> bool:
        """Verifica que las dependencias requeridas estén disponibles"""
        
        dependencias_basicas = [
            'json', 'csv', 'pathlib', 'datetime', 'os', 'sys'
        ]
        
        dependencias_behave = [
            'behave'
        ]
        
        dependencias_opcionales = [
            'faker', 'requests', 'sqlite3'
        ]
        
        success = True
        
        # Dependencias básicas (siempre deben estar)
        for dep in dependencias_basicas:
            try:
                __import__(dep)
                print(f"✅ Dependencia básica: {dep}")
            except ImportError:
                self.errores.append(f"❌ Dependencia básica faltante: {dep}")
                success = False
        
        # Dependencias de Behave (importantes pero no críticas para verificación)
        for dep in dependencias_behave:
            try:
                __import__(dep)
                print(f"✅ Dependencia Behave: {dep}")
            except ImportError:
                self.warnings.append(f"⚠️  Dependencia Behave no instalada: {dep}")
                print(f"⚠️  {dep} no instalado (ejecutar: pip install behave)")
        
        # Dependencias opcionales
        for dep in dependencias_opcionales:
            try:
                __import__(dep)
                print(f"✅ Dependencia opcional: {dep}")
            except ImportError:
                self.warnings.append(f"⚠️  Dependencia opcional no disponible: {dep}")
        
        return success
    
    def _ejecutar_tests_integracion(self) -> bool:
        """Ejecuta tests de integración básicos"""
        
        print("🧪 Ejecutando tests de funcionalidad básica...")
        
        success = True
        test_count = 0
        
        try:
            # Test 1: Verificar que se puede crear una calculadora
            test_count += 1
            import importlib.util
            
            steps_path = self.modulo_path / 'features' / 'steps' / 'calculadora_steps.py'
            spec = importlib.util.spec_from_file_location("calc_test", steps_path)
            calc_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(calc_module)
            
            calc = calc_module.Calculadora()
            
            # Test 2: Operaciones básicas
            test_count += 1
            assert calc.sumar(5, 3) == 8, "Error en suma"
            print("  ✅ Test suma: 5 + 3 = 8")
            
            test_count += 1  
            assert calc.restar(10, 4) == 6, "Error en resta"
            print("  ✅ Test resta: 10 - 4 = 6")
            
            test_count += 1
            assert calc.multiplicar(3, 4) == 12, "Error en multiplicación"
            print("  ✅ Test multiplicación: 3 * 4 = 12")
            
            # Test 3: División por cero
            test_count += 1
            result = calc.dividir(10, 0)
            assert result is None, "División por cero debería retornar None"
            assert calc.error is not None, "Debería haber un error registrado"
            print("  ✅ Test división por cero maneja error")
            
            # Test 4: Historial
            test_count += 1
            calc.reset()
            calc.sumar(1, 1)
            assert len(calc.historial) > 0, "Historial no se está guardando"
            print("  ✅ Test historial funciona")
            
            self.tests_passed = test_count
            
        except Exception as e:
            self.errores.append(f"❌ Error en tests de integración: {e}")
            success = False
        
        self.tests_total = test_count
        return success
    
    def _generar_reporte_final(self):
        """Genera reporte final de la verificación"""
        
        print(f"\n{'='*60}")
        print("📊 REPORTE FINAL DE VERIFICACIÓN")
        print(f"{'='*60}")
        
        # Estadísticas básicas
        print(f"📁 Módulo: 04-behave-bdd")
        print(f"📅 Fecha verificación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🧪 Tests ejecutados: {self.tests_passed}/{self.tests_total}")
        
        # Resultado general
        if len(self.errores) == 0:
            print(f"\n🎉 MÓDULO COMPLETADO EXITOSAMENTE")
            print(f"✅ Todos los componentes verificados")
            resultado = "COMPLETADO"
        else:
            print(f"\n❌ MÓDULO INCOMPLETO")
            print(f"❌ {len(self.errores)} errores encontrados")
            resultado = "INCOMPLETO"
        
        # Mostrar errores
        if self.errores:
            print(f"\n🚨 ERRORES ENCONTRADOS:")
            for error in self.errores:
                print(f"  {error}")
        
        # Mostrar warnings
        if self.warnings:
            print(f"\n⚠️  ADVERTENCIAS:")
            for warning in self.warnings:
                print(f"  {warning}")
        
        # Componentes verificados
        componentes = {
            "README.md": "✅" if (self.modulo_path / "README.md").exists() else "❌",
            "ejercicio_data_driven.py": "✅" if (self.modulo_path / "ejercicio_data_driven.py").exists() else "❌",
            "features/calculadora.feature": "✅" if (self.modulo_path / "features/calculadora.feature").exists() else "❌",
            "features/environment.py": "✅" if (self.modulo_path / "features/environment.py").exists() else "❌",
            "features/steps/calculadora_steps.py": "✅" if (self.modulo_path / "features/steps/calculadora_steps.py").exists() else "❌"
        }
        
        print(f"\n📋 COMPONENTES DEL MÓDULO:")
        for componente, status in componentes.items():
            print(f"  {status} {componente}")
        
        # Puntuación final
        total_componentes = len(componentes)
        componentes_completados = sum(1 for status in componentes.values() if status == "✅")
        porcentaje = (componentes_completados / total_componentes) * 100
        
        print(f"\n📊 COMPLETITUD: {componentes_completados}/{total_componentes} ({porcentaje:.1f}%)")
        
        # Guardar reporte en archivo
        reporte_data = {
            "modulo": "04-behave-bdd",
            "fecha_verificacion": datetime.now().isoformat(),
            "resultado": resultado,
            "completitud_porcentaje": porcentaje,
            "tests_ejecutados": self.tests_passed,
            "tests_totales": self.tests_total,
            "errores": self.errores,
            "warnings": self.warnings,
            "componentes": componentes
        }
        
        try:
            reporte_path = self.modulo_path / "reporte_verificacion.json"
            with open(reporte_path, 'w', encoding='utf-8') as f:
                json.dump(reporte_data, f, indent=2, ensure_ascii=False)
            print(f"\n💾 Reporte guardado en: {reporte_path}")
        except Exception as e:
            print(f"\n⚠️  No se pudo guardar el reporte: {e}")
        
        print(f"\n{'='*60}")


def main():
    """Función principal"""
    
    # Cambiar al directorio del módulo si es necesario
    modulo_dir = Path(__file__).parent
    os.chdir(modulo_dir)
    
    # Crear verificador y ejecutar
    verificador = VerificadorModuloBehave()
    success = verificador.ejecutar_verificacion_completa()
    
    # Salir con código apropiado
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()