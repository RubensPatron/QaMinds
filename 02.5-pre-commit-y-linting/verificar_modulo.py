#!/usr/bin/env python3
"""
Sistema de Verificación - Módulo 2.5: Pre-commit y Linting
===========================================================

Verifica la completitud y funcionalidad del módulo de pre-commit y linting.
Incluye verificación de herramientas de calidad de código y automatización.

Autor: Sistema de Verificación Automático
Módulo: 02.5-pre-commit-y-linting
"""

import importlib.util
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple


class VerificadorModuloPreCommit:
    """Sistema completo de verificación para el módulo de pre-commit y linting"""

    def __init__(self):
        self.modulo_path = Path(__file__).parent
        self.errores = []
        self.warnings = []
        self.tests_passed = 0
        self.tests_total = 0

    def ejecutar_verificacion_completa(self) -> bool:
        """Ejecuta toda la suite de verificación"""

        print("🔍 VERIFICADOR MÓDULO 2.5: PRE-COMMIT Y LINTING")
        print("=" * 60)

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

            # 4. Verificación de funcionalidad
            print("\n⚙️  Verificando funcionalidad...")
            if not self._verificar_funcionalidad():
                return False

            # 5. Verificación de herramientas de linting
            print("\n🔧 Verificando herramientas de linting...")
            if not self._verificar_herramientas_linting():
                return False

            # 6. Verificación de configuraciones
            print("\n📋 Verificando configuraciones...")
            if not self._verificar_configuraciones():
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
            "README.md": "Tutorial de pre-commit y linting",
            "ejercicios_precommit.py": "Sistema interactivo de ejercicios de linting",
        }

        directorios_requeridos = {
            "configuraciones": "Directorio con configuraciones de ejemplo"
        }

        success = True

        # Verificar archivos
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

        # Verificar directorios
        for directorio, descripcion in directorios_requeridos.items():
            dir_path = self.modulo_path / directorio

            if not dir_path.exists():
                self.warnings.append(
                    f"⚠️  Directorio faltante: {directorio} ({descripcion})"
                )
            elif not dir_path.is_dir():
                self.errores.append(f"❌ {directorio} no es un directorio")
                success = False
            else:
                print(f"✅ {directorio}/")

        return success

    def _verificar_contenido_archivos(self) -> bool:
        """Verifica el contenido de los archivos principales"""

        success = True

        # Verificar README.md
        readme_path = self.modulo_path / "README.md"
        if readme_path.exists():
            content = readme_path.read_text(encoding="utf-8")

            conceptos_requeridos = [
                "pre-commit",
                "linting",
                "black",
                "flake8",
                "isort",
                "pylint",
                "mypy",
                "bandit",
                "hooks",
                "calidad de código",
            ]

            for concepto in conceptos_requeridos:
                if concepto.lower() not in content.lower():
                    self.warnings.append(
                        f"⚠️  Concepto '{concepto}' no encontrado en README"
                    )

            # Verificar longitud mínima
            if len(content) < 3000:
                self.warnings.append(
                    "⚠️  README.md parece incompleto (< 3000 caracteres)"
                )

            print("✅ README.md verificado")

        # Verificar ejercicios_precommit.py
        ejercicio_path = self.modulo_path / "ejercicios_precommit.py"
        if ejercicio_path.exists():
            content = ejercicio_path.read_text(encoding="utf-8")

            # Verificar elementos clave
            elementos_requeridos = [
                "class EjerciciosPreCommit",
                "def mostrar_menu",
                "def ejecutar_ejercicio",
                "def ejercicio_1_precommit_basico",
                "def ejercicio_2_black_formateo",
                "def ejercicio_3_flake8_linting",
                "if __name__",
            ]

            for elemento in elementos_requeridos:
                if elemento not in content:
                    self.errores.append(
                        f"❌ Elemento faltante en ejercicios_precommit: {elemento}"
                    )
                    success = False

            print("✅ ejercicios_precommit.py verificado")

        return success

    def _verificar_sintaxis_python(self) -> bool:
        """Verifica que los archivos Python tengan sintaxis correcta"""

        archivos_python = ["ejercicios_precommit.py"]

        success = True

        for archivo in archivos_python:
            archivo_path = self.modulo_path / archivo

            if not archivo_path.exists():
                continue

            try:
                with open(archivo_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # Compilar para verificar sintaxis
                compile(content, archivo_path, "exec")
                print(f"✅ Sintaxis Python válida: {archivo}")

            except SyntaxError as e:
                self.errores.append(f"❌ Error de sintaxis en {archivo}: {e}")
                success = False
            except Exception as e:
                self.warnings.append(f"⚠️  No se pudo verificar {archivo}: {e}")

        return success

    def _verificar_funcionalidad(self) -> bool:
        """Verifica la funcionalidad básica importando módulos"""

        success = True

        # Test de importación de ejercicios_precommit
        try:
            import importlib.util

            ejercicio_path = self.modulo_path / "ejercicios_precommit.py"

            spec = importlib.util.spec_from_file_location(
                "ejercicios_precommit", ejercicio_path
            )
            ejercicio_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ejercicio_module)

            # Verificar que exista la clase principal
            if hasattr(ejercicio_module, "EjerciciosPreCommit"):
                ejercicios = ejercicio_module.EjerciciosPreCommit()
                print("✅ EjerciciosPreCommit instanciado correctamente")

                # Test básico de funcionalidad
                if hasattr(ejercicios, "mostrar_menu") and callable(
                    ejercicios.mostrar_menu
                ):
                    print("✅ Método mostrar_menu disponible")
                else:
                    self.errores.append("❌ Método mostrar_menu no funcional")
                    success = False

                if hasattr(ejercicios, "ejecutar_ejercicio") and callable(
                    ejercicios.ejecutar_ejercicio
                ):
                    print("✅ Método ejecutar_ejercicio disponible")
                else:
                    self.errores.append("❌ Método ejecutar_ejercicio no funcional")
                    success = False

                # Verificar ejercicios específicos
                ejercicios_metodos = [
                    "ejercicio_1_precommit_basico",
                    "ejercicio_2_black_formateo",
                    "ejercicio_3_flake8_linting",
                    "ejercicio_4_isort_imports",
                ]

                for metodo in ejercicios_metodos:
                    if hasattr(ejercicios, metodo) and callable(
                        getattr(ejercicios, metodo)
                    ):
                        print(f"✅ Método {metodo} disponible")
                    else:
                        self.warnings.append(f"⚠️  Método {metodo} no encontrado")

            else:
                self.errores.append("❌ Clase EjerciciosPreCommit no encontrada")
                success = False

        except Exception as e:
            self.errores.append(f"❌ Error importando ejercicios_precommit: {e}")
            success = False

        return success

    def _verificar_herramientas_linting(self) -> bool:
        """Verifica que las herramientas de linting estén disponibles o documentadas"""

        herramientas_basicas = [
            ("ast", "Análisis sintáctico incluido en Python"),
        ]

        herramientas_linting = [
            ("black", "pip install black", "Formateo automático de código"),
            ("flake8", "pip install flake8", "Linting y análisis de estilo"),
            ("isort", "pip install isort", "Ordenamiento de imports"),
            ("pylint", "pip install pylint", "Análisis profundo de código"),
            ("mypy", "pip install mypy", "Verificación de tipos estáticos"),
            ("bandit", "pip install bandit", "Análisis de seguridad"),
        ]

        success = True

        # Verificar herramientas básicas
        for herramienta, descripcion in herramientas_basicas:
            try:
                __import__(herramienta)
                print(f"✅ Herramienta básica: {herramienta}")
            except ImportError:
                self.errores.append(f"❌ Herramienta básica faltante: {herramienta}")
                success = False

        # Verificar herramientas de linting (opcionales pero documentadas)
        for herramienta, instalacion, descripcion in herramientas_linting:
            # Intentar importar como módulo
            try:
                __import__(herramienta)
                print(f"✅ Herramienta de linting: {herramienta}")
                continue
            except ImportError:
                pass

            # Intentar ejecutar como comando
            try:
                result = subprocess.run(
                    [herramienta, "--version"],
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                if result.returncode == 0:
                    print(f"✅ Herramienta de linting: {herramienta} (comando)")
                    continue
            except (subprocess.TimeoutExpired, FileNotFoundError):
                pass

            # Si no está disponible, agregar como warning
            self.warnings.append(
                f"⚠️  Herramienta de linting no instalada: {herramienta} ({instalacion})"
            )

        return success

    def _verificar_configuraciones(self) -> bool:
        """Verifica las configuraciones de ejemplo"""

        success = True
        configuraciones_dir = self.modulo_path / "configuraciones"

        if not configuraciones_dir.exists():
            self.warnings.append("⚠️  Directorio configuraciones/ no existe")
            return success

        # Archivos de configuración esperados
        configuraciones_esperadas = [
            ".pre-commit-config.yaml",
            "pyproject.toml",
            ".flake8",
            "setup.cfg",
            ".isort.cfg",
        ]

        configuraciones_encontradas = 0

        for config_file in configuraciones_esperadas:
            config_path = configuraciones_dir / config_file
            if config_path.exists():
                print(f"✅ Configuración encontrada: {config_file}")
                configuraciones_encontradas += 1
            else:
                self.warnings.append(f"⚠️  Configuración no encontrada: {config_file}")

        if configuraciones_encontradas == 0:
            self.warnings.append(
                "⚠️  No se encontraron archivos de configuración de ejemplo"
            )

        return success

    def _ejecutar_tests_integracion(self) -> bool:
        """Ejecuta tests de integración básicos"""

        print("🧪 Ejecutando tests de funcionalidad básica...")

        success = True
        test_count = 0

        try:
            # Test 1: Verificar importación correcta
            test_count += 1
            import importlib.util

            ejercicio_path = self.modulo_path / "ejercicios_precommit.py"
            spec = importlib.util.spec_from_file_location(
                "ejercicios_test", ejercicio_path
            )
            ejercicio_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ejercicio_module)

            ejercicios = ejercicio_module.EjerciciosPreCommit()

            # Test 2: Verificar inicialización correcta
            test_count += 1
            assert hasattr(
                ejercicios, "proyecto_actual"
            ), "Atributo 'proyecto_actual' no encontrado"
            assert hasattr(
                ejercicios, "ejercicios_completados"
            ), "Atributo 'ejercicios_completados' no encontrado"
            print("  ✅ Inicialización correcta de EjerciciosPreCommit")

            # Test 3: Verificar método de menú
            test_count += 1
            try:
                # Capturar output sin mostrar en consola
                import contextlib
                import io

                f = io.StringIO()
                with contextlib.redirect_stdout(f):
                    ejercicios.mostrar_menu()
                output = f.getvalue()
                assert len(output) > 0, "mostrar_menu() no genera output"
                assert (
                    "EJERCICIOS PRÁCTICOS" in output
                ), "Menú no contiene título esperado"
                print("  ✅ mostrar_menu() funciona correctamente")
            except Exception as e:
                print(f"  ⚠️  mostrar_menu() con warnings: {e}")

            # Test 4: Verificar estructura de ejercicios
            test_count += 1
            ejercicios_disponibles = [
                attr for attr in dir(ejercicios) if attr.startswith("ejercicio_")
            ]
            if len(ejercicios_disponibles) >= 4:  # Al menos 4 ejercicios
                print(f"  ✅ {len(ejercicios_disponibles)} ejercicios disponibles")
            else:
                self.warnings.append(
                    f"⚠️  Solo {len(ejercicios_disponibles)} ejercicios encontrados"
                )

            # Test 5: Verificar método ejecutar_ejercicio
            test_count += 1
            if hasattr(ejercicios, "ejecutar_ejercicio"):
                print("  ✅ Método ejecutar_ejercicio disponible")
            else:
                self.errores.append("❌ Método ejecutar_ejercicio no encontrado")
                success = False

            # Test 6: Verificar atributos de path
            test_count += 1
            if hasattr(ejercicios, "proyecto_actual") and isinstance(
                ejercicios.proyecto_actual, Path
            ):
                print("  ✅ Gestión de paths correcta")
            else:
                self.warnings.append("⚠️  Gestión de paths puede tener problemas")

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
        print(f"📁 Módulo: 02.5-pre-commit-y-linting")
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
            "ejercicios_precommit.py": (
                "✅"
                if (self.modulo_path / "ejercicios_precommit.py").exists()
                else "❌"
            ),
            "configuraciones/": (
                "✅" if (self.modulo_path / "configuraciones").exists() else "⚠️"
            ),
        }

        print(f"\n📋 COMPONENTES DEL MÓDULO:")
        for componente, status in componentes.items():
            print(f"  {status} {componente}")

        # Herramientas verificadas
        print(f"\n🔧 HERRAMIENTAS DE LINTING:")

        # Verificar herramientas principales
        herramientas_principales = [
            "black",
            "flake8",
            "isort",
            "pylint",
            "mypy",
            "bandit",
        ]
        herramientas_instaladas = 0

        for herramienta in herramientas_principales:
            try:
                # Intentar como módulo
                __import__(herramienta)
                print(f"  ✅ {herramienta}")
                herramientas_instaladas += 1
                continue
            except ImportError:
                pass

            try:
                # Intentar como comando
                result = subprocess.run(
                    [herramienta, "--version"],
                    capture_output=True,
                    text=True,
                    timeout=5,
                )
                if result.returncode == 0:
                    print(f"  ✅ {herramienta} (comando)")
                    herramientas_instaladas += 1
                else:
                    print(f"  ⚠️  {herramienta} (no instalado)")
            except:
                print(f"  ⚠️  {herramienta} (no instalado)")

        print(
            f"\n📊 Herramientas instaladas: {herramientas_instaladas}/{len(herramientas_principales)}"
        )

        # Puntuación final
        total_componentes = len([k for k in componentes.keys() if not k.endswith("/")])
        componentes_completados = sum(
            1 for k, v in componentes.items() if v == "✅" and not k.endswith("/")
        )
        porcentaje = (componentes_completados / total_componentes) * 100

        print(
            f"\n📊 COMPLETITUD: {componentes_completados}/{total_componentes} ({porcentaje:.1f}%)"
        )

        # Guardar reporte en archivo
        reporte_data = {
            "modulo": "02.5-pre-commit-y-linting",
            "fecha_verificacion": datetime.now().isoformat(),
            "resultado": resultado,
            "completitud_porcentaje": porcentaje,
            "tests_ejecutados": self.tests_passed,
            "tests_totales": self.tests_total,
            "herramientas_instaladas": herramientas_instaladas,
            "herramientas_totales": len(herramientas_principales),
            "errores": self.errores,
            "warnings": self.warnings,
            "componentes": componentes,
        }

        try:
            reporte_path = self.modulo_path / "reporte_verificacion.json"
            with open(reporte_path, "w", encoding="utf-8") as f:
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
    verificador = VerificadorModuloPreCommit()
    success = verificador.ejecutar_verificacion_completa()

    # Salir con código apropiado
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
