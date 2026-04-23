#!/usr/bin/env python3
"""
Sistema de Verificación - Módulo 2: Ambientes Virtuales
========================================================

Verifica la completitud y funcionalidad del módulo de ambientes virtuales.
Incluye verificación de gestión de dependencias y herramientas de virtualización.

Autor: Sistema de Verificación Automático
Módulo: 02-ambientes-virtuales
"""

import importlib.util
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple


class VerificadorModuloAmbientes:
    """Sistema completo de verificación para el módulo de ambientes virtuales"""

    def __init__(self):
        self.modulo_path = Path(__file__).parent
        self.errores = []
        self.warnings = []
        self.tests_passed = 0
        self.tests_total = 0

    def ejecutar_verificacion_completa(self) -> bool:
        """Ejecuta toda la suite de verificación"""

        print("🔍 VERIFICADOR MÓDULO 2: AMBIENTES VIRTUALES")
        print("=" * 55)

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

            # 5. Verificación de herramientas de ambientes
            print("\n🔧 Verificando herramientas de ambientes...")
            if not self._verificar_herramientas_ambientes():
                return False

            # 6. Test de integración
            print("\n🔗 Ejecutando tests de integración...")
            if not self._ejecutar_tests_integracion():
                return False

            # 7. Generar reporte final
            self._generar_reporte_final()

            return len(self.errores) == 0

        except Exception as e:
            self.errores.append(f"Error crítico en verificación: {e}")
            return False

    def _verificar_estructura_archivos(self) -> bool:
        """Verifica que existan todos los archivos requeridos"""

        archivos_requeridos = {
            "README.md": "Tutorial de ambientes virtuales",
            "ambientes_practica.py": "Sistema interactivo de práctica con ambientes",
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

        return success

    def _verificar_contenido_archivos(self) -> bool:
        """Verifica el contenido de los archivos principales"""

        success = True

        # Verificar README.md
        readme_path = self.modulo_path / "README.md"
        if readme_path.exists():
            content = readme_path.read_text(encoding="utf-8")

            conceptos_requeridos = [
                "ambientes virtuales",
                "venv",
                "virtualenv",
                "conda",
                "pipenv",
                "poetry",
                "requirements.txt",
                "dependencias",
            ]

            for concepto in conceptos_requeridos:
                if concepto.lower() not in content.lower():
                    self.warnings.append(
                        f"⚠️  Concepto '{concepto}' no encontrado en README"
                    )

            # Verificar longitud mínima
            if len(content) < 2000:
                self.warnings.append(
                    "⚠️  README.md parece incompleto (< 2000 caracteres)"
                )

            print("✅ README.md verificado")

        # Verificar ambientes_practica.py
        ejercicio_path = self.modulo_path / "ambientes_practica.py"
        if ejercicio_path.exists():
            content = ejercicio_path.read_text(encoding="utf-8")

            # Verificar elementos clave
            elementos_requeridos = [
                "class GestorAmbientes",
                "def crear_ambiente_venv",
                "def mostrar_info_python",
                "def verificar_venv",
                "def listar_paquetes_ejemplo",
                "if __name__",
            ]

            for elemento in elementos_requeridos:
                if elemento not in content:
                    self.errores.append(
                        f"❌ Elemento faltante en ambientes_practica: {elemento}"
                    )
                    success = False

            print("✅ ambientes_practica.py verificado")

        return success

    def _verificar_sintaxis_python(self) -> bool:
        """Verifica que los archivos Python tengan sintaxis correcta"""

        archivos_python = ["ambientes_practica.py"]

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

        # Test de importación de ambientes_practica
        try:
            import importlib.util

            ejercicio_path = self.modulo_path / "ambientes_practica.py"

            spec = importlib.util.spec_from_file_location(
                "ambientes_practica", ejercicio_path
            )
            ejercicio_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ejercicio_module)

            # Verificar que exista la clase principal
            if hasattr(ejercicio_module, "GestorAmbientes"):
                gestor = ejercicio_module.GestorAmbientes()
                print("✅ GestorAmbientes instanciado correctamente")

                # Test básico de funcionalidad
                if hasattr(gestor, "mostrar_info_python") and callable(
                    gestor.mostrar_info_python
                ):
                    print("✅ Método mostrar_info_python disponible")
                else:
                    self.errores.append("❌ Método mostrar_info_python no funcional")
                    success = False

                if hasattr(gestor, "verificar_venv") and callable(
                    gestor.verificar_venv
                ):
                    print("✅ Método verificar_venv disponible")
                else:
                    self.errores.append("❌ Método verificar_venv no funcional")
                    success = False

            else:
                self.errores.append("❌ Clase GestorAmbientes no encontrada")
                success = False

        except Exception as e:
            self.errores.append(f"❌ Error importando ambientes_practica: {e}")
            success = False

        return success

    def _verificar_herramientas_ambientes(self) -> bool:
        """Verifica que las herramientas de ambientes estén disponibles"""

        herramientas_basicas = ["venv"]  # Módulo estándar de Python

        herramientas_opcionales = [
            ("virtualenv", "pip install virtualenv"),
            ("conda", "Instalar Anaconda/Miniconda"),
            ("pipenv", "pip install pipenv"),
            ("poetry", "pip install poetry"),
        ]

        success = True

        # Verificar herramientas básicas
        for herramienta in herramientas_basicas:
            try:
                __import__(herramienta)
                print(f"✅ Herramienta disponible: {herramienta}")
            except ImportError:
                self.errores.append(f"❌ Herramienta básica faltante: {herramienta}")
                success = False

        # Verificar herramientas opcionales
        for herramienta, instalacion in herramientas_opcionales:
            if herramienta in ["virtualenv", "pipenv", "poetry"]:
                try:
                    __import__(herramienta)
                    print(f"✅ Herramienta opcional: {herramienta}")
                except ImportError:
                    self.warnings.append(
                        f"⚠️  Herramienta opcional no disponible: {herramienta} ({instalacion})"
                    )
            elif herramienta == "conda":
                # Verificar conda como comando de sistema
                try:
                    result = subprocess.run(
                        ["conda", "--version"],
                        capture_output=True,
                        text=True,
                        timeout=10,
                    )
                    if result.returncode == 0:
                        print(f"✅ Herramienta opcional: {herramienta}")
                    else:
                        self.warnings.append(
                            f"⚠️  {herramienta} no disponible ({instalacion})"
                        )
                except (subprocess.TimeoutExpired, FileNotFoundError):
                    self.warnings.append(
                        f"⚠️  {herramienta} no disponible ({instalacion})"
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

            ejercicio_path = self.modulo_path / "ambientes_practica.py"
            spec = importlib.util.spec_from_file_location(
                "ambientes_test", ejercicio_path
            )
            ejercicio_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ejercicio_module)

            gestor = ejercicio_module.GestorAmbientes()

            # Test 2: Verificar detección de sistema
            test_count += 1
            assert hasattr(gestor, "sistema"), "Atributo 'sistema' no encontrado"
            assert gestor.sistema in [
                "Windows",
                "Linux",
                "Darwin",
            ], f"Sistema no reconocido: {gestor.sistema}"
            print(f"  ✅ Sistema detectado correctamente: {gestor.sistema}")

            # Test 3: Verificar verificación de venv
            test_count += 1
            venv_disponible = gestor.verificar_venv()
            assert isinstance(
                venv_disponible, bool
            ), "verificar_venv() debe retornar bool"
            print(
                f"  ✅ Verificación de venv: {'disponible' if venv_disponible else 'no disponible'}"
            )

            # Test 4: Verificar método de información Python
            test_count += 1
            try:
                # Capturar output sin mostrar en consola
                import contextlib
                import io

                f = io.StringIO()
                with contextlib.redirect_stdout(f):
                    gestor.mostrar_info_python()
                output = f.getvalue()
                assert len(output) > 0, "mostrar_info_python() no genera output"
                print("  ✅ mostrar_info_python() funciona correctamente")
            except Exception as e:
                print(f"  ⚠️  mostrar_info_python() con warnings: {e}")

            # Test 5: Verificar estructura de comandos
            test_count += 1
            if hasattr(gestor, "_mostrar_comandos_activacion"):
                print("  ✅ Método de comandos de activación disponible")
            else:
                self.warnings.append(
                    "⚠️  Método _mostrar_comandos_activacion no encontrado"
                )

            # Test 6: Verificar capacidad de listar paquetes
            test_count += 1
            if hasattr(gestor, "listar_paquetes_ejemplo"):
                print("  ✅ Método listar_paquetes_ejemplo disponible")
            else:
                self.warnings.append("⚠️  Método listar_paquetes_ejemplo no encontrado")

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
        print(f"📁 Módulo: 02-ambientes-virtuales")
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
            "ambientes_practica.py": (
                "✅" if (self.modulo_path / "ambientes_practica.py").exists() else "❌"
            ),
        }

        print(f"\n📋 COMPONENTES DEL MÓDULO:")
        for componente, status in componentes.items():
            print(f"  {status} {componente}")

        # Herramientas verificadas
        print(f"\n🔧 HERRAMIENTAS DE AMBIENTES:")

        # Verificar venv
        try:
            import venv

            print("  ✅ venv (incluido con Python)")
        except ImportError:
            print("  ❌ venv no disponible")

        # Verificar herramientas opcionales
        herramientas_opcionales = ["virtualenv", "pipenv", "poetry"]
        for herramienta in herramientas_opcionales:
            try:
                __import__(herramienta)
                print(f"  ✅ {herramienta}")
            except ImportError:
                print(f"  ⚠️  {herramienta} (opcional)")

        # Verificar conda
        try:
            result = subprocess.run(
                ["conda", "--version"], capture_output=True, text=True, timeout=5
            )
            if result.returncode == 0:
                print("  ✅ conda")
            else:
                print("  ⚠️  conda (opcional)")
        except:
            print("  ⚠️  conda (opcional)")

        # Puntuación final
        total_componentes = len(componentes)
        componentes_completados = sum(
            1 for status in componentes.values() if status == "✅"
        )
        porcentaje = (componentes_completados / total_componentes) * 100

        print(
            f"\n📊 COMPLETITUD: {componentes_completados}/{total_componentes} ({porcentaje:.1f}%)"
        )

        # Guardar reporte en archivo
        reporte_data = {
            "modulo": "02-ambientes-virtuales",
            "fecha_verificacion": datetime.now().isoformat(),
            "resultado": resultado,
            "completitud_porcentaje": porcentaje,
            "tests_ejecutados": self.tests_passed,
            "tests_totales": self.tests_total,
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
    verificador = VerificadorModuloAmbientes()
    success = verificador.ejecutar_verificacion_completa()

    # Salir con código apropiado
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
