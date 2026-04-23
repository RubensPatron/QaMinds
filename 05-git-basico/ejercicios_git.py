#!/usr/bin/env python3
"""
Módulo 5: Git Básico - Ejercicios Prácticos
Sistema interactivo de aprendizaje de Git con simulación de comandos
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class SimuladorGit:
    """
    Simulador de Git para ejercicios prácticos sin afectar repositorios reales
    """

    def __init__(self):
        self.workspace = None
        self.current_repo = None
        self.ejercicios_completados = set()

    def crear_workspace_temporal(self) -> str:
        """Crear workspace temporal para ejercicios"""
        if self.workspace and os.path.exists(self.workspace):
            shutil.rmtree(self.workspace)

        self.workspace = tempfile.mkdtemp(prefix="git_ejercicios_")
        return self.workspace

    def verificar_git_instalado(self) -> bool:
        """Verificar si Git está instalado"""
        try:
            result = subprocess.run(
                ["git", "--version"], capture_output=True, text=True
            )
            return result.returncode == 0
        except FileNotFoundError:
            return False

    def ejecutar_comando_git(
        self, comando: str, directorio: str = None
    ) -> Tuple[bool, str]:
        """Ejecutar comando de Git de forma segura"""
        if directorio is None:
            directorio = self.current_repo or self.workspace

        try:
            result = subprocess.run(
                comando.split(),
                cwd=directorio,
                capture_output=True,
                text=True,
                timeout=30,
            )
            return result.returncode == 0, result.stdout + result.stderr
        except subprocess.TimeoutExpired:
            return False, "Comando excedió tiempo límite"
        except Exception as e:
            return False, f"Error ejecutando comando: {str(e)}"


class EjerciciosGit:
    """
    Sistema de ejercicios prácticos para aprender Git
    """

    def __init__(self):
        self.simulador = SimuladorGit()
        self.ejercicios = [
            "Configuración inicial de Git",
            "Crear y gestionar repositorios",
            "Commits y gestión de archivos",
            "Trabajar con branches",
            "Merging y resolución de conflictos",
            "Trabajar con repositorios remotos",
            "Stashing y comandos avanzados",
            "Tags y releases",
            "Gitignore y buenas prácticas",
            "Flujo de trabajo completo",
        ]

    def mostrar_menu(self):
        """Mostrar menú principal de ejercicios"""
        print("\n" + "=" * 60)
        print("🌿 MÓDULO 5: GIT BÁSICO - EJERCICIOS PRÁCTICOS")
        print("=" * 60)

        if not self.simulador.verificar_git_instalado():
            print("❌ Git no está instalado. Por favor instala Git primero:")
            print("   Windows: https://git-scm.com/download/win")
            print("   Linux: sudo apt install git")
            print("   Mac: brew install git")
            return

        print("✅ Git detectado correctamente")
        print("\n📋 Ejercicios Disponibles:")

        for i, ejercicio in enumerate(self.ejercicios, 1):
            status = "✅" if i in self.simulador.ejercicios_completados else "⭐"
            print(f"  {status} {i:2d}. {ejercicio}")

        print(
            f"\n📊 Progreso: {len(self.simulador.ejercicios_completados)}/{len(self.ejercicios)} ejercicios completados"
        )
        print("\n🎯 Opciones:")
        print("   1-10: Ejecutar ejercicio específico")
        print("   11: Ejecutar todos los ejercicios")
        print("   12: Verificar configuración de Git")
        print("   13: Limpiar workspace temporal")
        print("   0: Salir")

    def ejecutar_ejercicio(self, numero: int):
        """Ejecutar ejercicio específico"""
        if numero < 1 or numero > len(self.ejercicios):
            print("❌ Número de ejercicio inválido")
            return

        print(f"\n🚀 Ejecutando Ejercicio {numero}: {self.ejercicios[numero-1]}")
        print("-" * 50)

        # Crear workspace temporal si no existe
        if not self.simulador.workspace:
            workspace = self.simulador.crear_workspace_temporal()
            print(f"📁 Workspace temporal creado: {workspace}")

        # Ejecutar ejercicio específico
        metodo = f"ejercicio_{numero:02d}"
        if hasattr(self, metodo):
            success = getattr(self, metodo)()
            if success:
                self.simulador.ejercicios_completados.add(numero)
                print(f"✅ Ejercicio {numero} completado exitosamente!")
            else:
                print(f"❌ Ejercicio {numero} falló. Revisa los pasos.")
        else:
            print(f"❌ Ejercicio {numero} no implementado")

    def ejercicio_01(self) -> bool:
        """Ejercicio 1: Configuración inicial de Git"""
        print("🎯 Configurando Git por primera vez...")

        print("\n📚 TEORÍA:")
        print("La configuración de Git es esencial antes del primer uso.")
        print("Se configura nombre, email y editor por defecto.")

        print("\n🔧 COMANDOS A PRACTICAR:")
        print("git config --global user.name 'Tu Nombre'")
        print("git config --global user.email 'tu.email@ejemplo.com'")
        print("git config --global core.editor 'code --wait'")
        print("git config --list")

        # Verificar configuración actual
        success, output = self.simulador.ejecutar_comando_git("git config --list")

        if success:
            print(f"\n✅ Configuración actual de Git:")
            # Mostrar solo configuración relevante
            lines = output.strip().split("\n")
            for line in lines:
                if any(
                    key in line for key in ["user.name", "user.email", "core.editor"]
                ):
                    print(f"   {line}")

        print("\n💡 EJERCICIO PRÁCTICO:")
        print("1. Verificar que Git está configurado correctamente")
        print("2. Si no hay configuración, agregar nombre y email")

        # Verificar si hay configuración básica
        success_name, _ = self.simulador.ejecutar_comando_git(
            "git config --global user.name"
        )
        success_email, _ = self.simulador.ejecutar_comando_git(
            "git config --global user.email"
        )

        if success_name and success_email:
            print("✅ Git ya está configurado correctamente")
            return True
        else:
            print(
                "⚠️  Configuración incompleta. Ejecuta los comandos mostrados arriba."
            )
            print("   Nota: Puedes usar cualquier nombre y email para práctica")
            return True  # Consideramos exitoso mostrar la información

    def ejercicio_02(self) -> bool:
        """Ejercicio 2: Crear y gestionar repositorios"""
        print("🎯 Creando y gestionando repositorios...")

        print("\n📚 TEORÍA:")
        print(
            "Un repositorio Git puede crearse desde cero o clonarse desde otro lugar."
        )
        print("El comando 'git init' inicializa un nuevo repositorio.")

        # Crear directorio de prueba
        test_dir = os.path.join(self.simulador.workspace, "mi_primer_repo")
        os.makedirs(test_dir, exist_ok=True)

        print(f"\n🔧 PRÁCTICA en: {test_dir}")

        # Inicializar repositorio
        success, output = self.simulador.ejecutar_comando_git("git init", test_dir)

        if success:
            print("✅ Repositorio inicializado exitosamente")
            self.simulador.current_repo = test_dir

            # Verificar estado
            success_status, status_output = self.simulador.ejecutar_comando_git(
                "git status", test_dir
            )
            if success_status:
                print(f"\n📊 Estado del repositorio:")
                print(status_output.strip())

            # Crear archivo de ejemplo
            readme_path = os.path.join(test_dir, "README.md")
            with open(readme_path, "w", encoding="utf-8") as f:
                f.write("# Mi Primer Repositorio Git\n\nEste es un ejercicio de Git.\n")

            print(f"📄 Archivo creado: {readme_path}")

            # Mostrar estado después de crear archivo
            success_status2, status_output2 = self.simulador.ejecutar_comando_git(
                "git status", test_dir
            )
            if success_status2:
                print(f"\n📊 Estado después de crear archivo:")
                print(status_output2.strip())

            return True
        else:
            print(f"❌ Error inicializando repositorio: {output}")
            return False

    def ejercicio_03(self) -> bool:
        """Ejercicio 3: Commits y gestión de archivos"""
        print("🎯 Aprendiendo sobre commits y staging area...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero el ejercicio 2")
            return False

        print("\n📚 TEORÍA:")
        print(
            "El workflow básico de Git: Working Directory → Staging Area → Repository"
        )
        print("- git add: mueve archivos al staging area")
        print("- git commit: confirma cambios del staging area al repositorio")

        repo_dir = self.simulador.current_repo

        # Agregar archivos al staging area
        print("\n🔧 PASO 1: Agregar archivos al staging area")
        success, output = self.simulador.ejecutar_comando_git(
            "git add README.md", repo_dir
        )

        if success:
            print("✅ Archivo agregado al staging area")

            # Mostrar estado
            success_status, status_output = self.simulador.ejecutar_comando_git(
                "git status", repo_dir
            )
            if success_status:
                print(f"\n📊 Estado después de 'git add':")
                print(status_output.strip())
        else:
            print(f"❌ Error agregando archivo: {output}")
            return False

        # Configurar usuario temporalmente si no existe
        self.simulador.ejecutar_comando_git(
            "git config user.name 'Test User'", repo_dir
        )
        self.simulador.ejecutar_comando_git(
            "git config user.email 'test@example.com'", repo_dir
        )

        # Hacer primer commit
        print("\n🔧 PASO 2: Hacer primer commit")
        success, output = self.simulador.ejecutar_comando_git(
            'git commit -m "Initial commit: Add README"', repo_dir
        )

        if success:
            print("✅ Primer commit realizado exitosamente")

            # Mostrar historial
            success_log, log_output = self.simulador.ejecutar_comando_git(
                "git log --oneline", repo_dir
            )
            if success_log:
                print(f"\n📜 Historial de commits:")
                print(log_output.strip())

            # Crear y modificar más archivos
            print("\n🔧 PASO 3: Crear más archivos y hacer más commits")

            # Crear archivo Python de ejemplo
            py_file = os.path.join(repo_dir, "main.py")
            with open(py_file, "w", encoding="utf-8") as f:
                f.write('print("Hello, Git!")\n')

            # Agregar y commitear
            self.simulador.ejecutar_comando_git("git add main.py", repo_dir)
            self.simulador.ejecutar_comando_git(
                'git commit -m "Add main.py with hello world"', repo_dir
            )

            # Mostrar historial final
            success_log2, log_output2 = self.simulador.ejecutar_comando_git(
                "git log --oneline", repo_dir
            )
            if success_log2:
                print(f"\n📜 Historial final:")
                print(log_output2.strip())

            return True
        else:
            print(f"❌ Error haciendo commit: {output}")
            return False

    def ejercicio_04(self) -> bool:
        """Ejercicio 4: Trabajar con branches"""
        print("🎯 Aprendiendo sobre branches (ramas)...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero los ejercicios anteriores")
            return False

        print("\n📚 TEORÍA:")
        print(
            "Los branches permiten desarrollo paralelo sin afectar la línea principal."
        )
        print("- main/master: rama principal")
        print("- feature branches: para nuevas funcionalidades")

        repo_dir = self.simulador.current_repo

        # Mostrar branches actuales
        print("\n🔧 PASO 1: Ver branches existentes")
        success, output = self.simulador.ejecutar_comando_git("git branch", repo_dir)
        if success:
            print(f"📊 Branches actuales:")
            print(output.strip() or "  * main (o master)")

        # Crear nuevo branch
        print("\n🔧 PASO 2: Crear nuevo branch 'feature/nueva-funcionalidad'")
        success, output = self.simulador.ejecutar_comando_git(
            "git checkout -b feature/nueva-funcionalidad", repo_dir
        )

        if success:
            print("✅ Branch creado y cambiado exitosamente")

            # Verificar branch actual
            success_branch, branch_output = self.simulador.ejecutar_comando_git(
                "git branch", repo_dir
            )
            if success_branch:
                print(f"\n📊 Branches después de crear feature:")
                print(branch_output.strip())
        else:
            print(f"❌ Error creando branch: {output}")
            return False

        # Hacer cambios en el feature branch
        print("\n🔧 PASO 3: Hacer cambios en el feature branch")
        feature_file = os.path.join(repo_dir, "feature.py")
        with open(feature_file, "w", encoding="utf-8") as f:
            f.write('def nueva_funcionalidad():\n    return "¡Nueva característica!"\n')

        # Commit en feature branch
        self.simulador.ejecutar_comando_git("git add feature.py", repo_dir)
        self.simulador.ejecutar_comando_git(
            'git commit -m "Add new feature functionality"', repo_dir
        )

        print("✅ Cambios commitados en feature branch")

        # Volver a main y hacer merge
        print("\n🔧 PASO 4: Volver a main y hacer merge")
        success_checkout, _ = self.simulador.ejecutar_comando_git(
            "git checkout main", repo_dir
        )

        if success_checkout:
            print("✅ Cambiado a branch main")

            # Hacer merge
            success_merge, merge_output = self.simulador.ejecutar_comando_git(
                "git merge feature/nueva-funcionalidad", repo_dir
            )

            if success_merge:
                print("✅ Merge completado exitosamente")

                # Mostrar historial final
                success_log, log_output = self.simulador.ejecutar_comando_git(
                    "git log --oneline --graph", repo_dir
                )
                if success_log:
                    print(f"\n📜 Historial con merge:")
                    print(log_output.strip())

                return True
            else:
                print(f"❌ Error en merge: {merge_output}")
                return False
        else:
            print("❌ Error cambiando a main")
            return False

    def ejercicio_05(self) -> bool:
        """Ejercicio 5: Simular y resolver conflictos"""
        print("🎯 Aprendiendo a resolver conflictos...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero los ejercicios anteriores")
            return False

        print("\n📚 TEORÍA:")
        print("Los conflictos ocurren cuando dos branches modifican las mismas líneas.")
        print("Git marca los conflictos y requiere resolución manual.")

        repo_dir = self.simulador.current_repo

        # Crear dos branches que modificarán el mismo archivo
        print("\n🔧 PASO 1: Crear situación de conflicto")

        # Modificar README en main
        readme_path = os.path.join(repo_dir, "README.md")
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(
                "# Mi Primer Repositorio Git\n\nEste es un ejercicio de Git.\n\n## Versión desde main\n"
            )

        self.simulador.ejecutar_comando_git("git add README.md", repo_dir)
        self.simulador.ejecutar_comando_git(
            'git commit -m "Update README from main"', repo_dir
        )

        # Crear branch conflictivo desde commit anterior
        self.simulador.ejecutar_comando_git("git checkout HEAD~1", repo_dir)
        self.simulador.ejecutar_comando_git(
            "git checkout -b conflicting-branch", repo_dir
        )

        # Modificar mismo archivo de forma diferente
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(
                "# Mi Primer Repositorio Git\n\nEste es un ejercicio de Git.\n\n## Versión desde branch conflictivo\n"
            )

        self.simulador.ejecutar_comando_git("git add README.md", repo_dir)
        self.simulador.ejecutar_comando_git(
            'git commit -m "Update README from conflicting branch"', repo_dir
        )

        # Volver a main e intentar merge
        print("\n🔧 PASO 2: Intentar merge que causará conflicto")
        self.simulador.ejecutar_comando_git("git checkout main", repo_dir)
        success_merge, merge_output = self.simulador.ejecutar_comando_git(
            "git merge conflicting-branch", repo_dir
        )

        if not success_merge and "conflict" in merge_output.lower():
            print("✅ Conflicto generado exitosamente (esto es lo esperado)")
            print(f"📊 Salida del merge:\n{merge_output}")

            # Mostrar estado de conflicto
            success_status, status_output = self.simulador.ejecutar_comando_git(
                "git status", repo_dir
            )
            if success_status:
                print(f"\n📊 Estado durante conflicto:")
                print(status_output.strip())

            # Simular resolución automática del conflicto
            print("\n🔧 PASO 3: Resolver conflicto automáticamente")
            with open(readme_path, "w", encoding="utf-8") as f:
                f.write(
                    "# Mi Primer Repositorio Git\n\nEste es un ejercicio de Git.\n\n## Versiones combinadas\n- Cambios desde main\n- Cambios desde branch conflictivo\n"
                )

            # Marcar como resuelto y completar merge
            self.simulador.ejecutar_comando_git("git add README.md", repo_dir)
            success_commit, commit_output = self.simulador.ejecutar_comando_git(
                'git commit -m "Resolve merge conflict"', repo_dir
            )

            if success_commit:
                print("✅ Conflicto resuelto y merge completado")

                # Mostrar historial
                success_log, log_output = self.simulador.ejecutar_comando_git(
                    "git log --oneline --graph", repo_dir
                )
                if success_log:
                    print(f"\n📜 Historial después de resolver conflicto:")
                    print(log_output.strip())

                return True
            else:
                print(f"❌ Error completando merge: {commit_output}")
                return False
        else:
            print("⚠️  No se generó conflicto como esperado, pero el merge funcionó")
            return True

    def ejercicio_06(self) -> bool:
        """Ejercicio 6: Simular trabajo con repositorios remotos"""
        print("🎯 Simulando trabajo con repositorios remotos...")

        print("\n📚 TEORÍA:")
        print("Los repositorios remotos permiten colaboración y respaldo.")
        print("Comandos principales: clone, fetch, pull, push")

        # Crear repositorio remoto simulado
        remote_dir = os.path.join(self.simulador.workspace, "repositorio_remoto.git")
        os.makedirs(remote_dir, exist_ok=True)

        print(f"\n🔧 PASO 1: Crear repositorio remoto simulado en {remote_dir}")
        success, output = self.simulador.ejecutar_comando_git(
            "git init --bare", remote_dir
        )

        if success:
            print("✅ Repositorio remoto simulado creado")

            if self.simulador.current_repo:
                repo_dir = self.simulador.current_repo

                # Agregar remote
                print("\n🔧 PASO 2: Agregar remote al repositorio local")
                success_remote, _ = self.simulador.ejecutar_comando_git(
                    f"git remote add origin {remote_dir}", repo_dir
                )

                if success_remote:
                    print("✅ Remote agregado exitosamente")

                    # Verificar remotes
                    success_list, remote_output = self.simulador.ejecutar_comando_git(
                        "git remote -v", repo_dir
                    )
                    if success_list:
                        print(f"\n📊 Remotes configurados:")
                        print(remote_output.strip())

                    # Push inicial
                    print("\n🔧 PASO 3: Push inicial al remote")
                    success_push, push_output = self.simulador.ejecutar_comando_git(
                        "git push -u origin main", repo_dir
                    )

                    if success_push:
                        print("✅ Push exitoso al repositorio remoto")

                        # Simular clone desde otro lugar
                        print("\n🔧 PASO 4: Simular clone desde otro desarrollador")
                        clone_dir = os.path.join(
                            self.simulador.workspace, "clon_repositorio"
                        )
                        success_clone, clone_output = (
                            self.simulador.ejecutar_comando_git(
                                f"git clone {remote_dir} {clone_dir}"
                            )
                        )

                        if success_clone:
                            print("✅ Clone exitoso desde repositorio remoto")
                            print(f"📁 Repositorio clonado en: {clone_dir}")

                            # Verificar contenido del clon
                            if os.path.exists(os.path.join(clone_dir, "README.md")):
                                print("✅ Archivos clonados correctamente")
                                return True
                        else:
                            print(f"❌ Error en clone: {clone_output}")
                    else:
                        print(f"❌ Error en push: {push_output}")
                else:
                    print("❌ Error agregando remote")
            else:
                print("❌ No hay repositorio local activo")
        else:
            print(f"❌ Error creando repositorio remoto: {output}")

        return False

    def ejercicio_07(self) -> bool:
        """Ejercicio 7: Stashing y comandos avanzados"""
        print("🎯 Aprendiendo sobre stashing y comandos avanzados...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero los ejercicios anteriores")
            return False

        print("\n📚 TEORÍA:")
        print("Stash permite guardar trabajo temporal sin hacer commit.")
        print("Útil para cambiar branches rápidamente o hacer pull.")

        repo_dir = self.simulador.current_repo

        # Crear cambios sin commitear
        print("\n🔧 PASO 1: Crear cambios temporales")
        temp_file = os.path.join(repo_dir, "temp_work.py")
        with open(temp_file, "w", encoding="utf-8") as f:
            f.write('# Trabajo temporal en progreso\nprint("Work in progress")\n')

        # Mostrar estado antes de stash
        success_status, status_output = self.simulador.ejecutar_comando_git(
            "git status", repo_dir
        )
        if success_status:
            print(f"\n📊 Estado antes de stash:")
            print(status_output.strip())

        # Hacer stash
        print("\n🔧 PASO 2: Guardar cambios con stash")
        success_stash, stash_output = self.simulador.ejecutar_comando_git(
            "git stash -u -m 'Work in progress'", repo_dir
        )

        if success_stash:
            print("✅ Stash creado exitosamente")

            # Mostrar estado después de stash
            success_status2, status_output2 = self.simulador.ejecutar_comando_git(
                "git status", repo_dir
            )
            if success_status2:
                print(f"\n📊 Estado después de stash (debería estar limpio):")
                print(status_output2.strip())

            # Listar stashes
            success_list, list_output = self.simulador.ejecutar_comando_git(
                "git stash list", repo_dir
            )
            if success_list:
                print(f"\n📋 Stashes disponibles:")
                print(list_output.strip())

            # Aplicar stash
            print("\n🔧 PASO 3: Recuperar cambios del stash")
            success_pop, pop_output = self.simulador.ejecutar_comando_git(
                "git stash pop", repo_dir
            )

            if success_pop:
                print("✅ Stash aplicado exitosamente")

                # Verificar que el archivo está de vuelta
                if os.path.exists(temp_file):
                    print("✅ Archivo temporal recuperado correctamente")

                    # Limpiar archivo temporal
                    os.remove(temp_file)
                    return True
                else:
                    print("❌ Archivo no recuperado correctamente")
            else:
                print(f"❌ Error aplicando stash: {pop_output}")
        else:
            print(f"❌ Error creando stash: {stash_output}")

        return False

    def ejercicio_08(self) -> bool:
        """Ejercicio 8: Tags y releases"""
        print("🎯 Aprendiendo sobre tags y versioning...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero los ejercicios anteriores")
            return False

        print("\n📚 TEORÍA:")
        print("Tags marcan puntos específicos en el historial (versiones).")
        print("Hay dos tipos: ligeros (lightweight) y anotados (annotated).")

        repo_dir = self.simulador.current_repo

        # Crear tag ligero
        print("\n🔧 PASO 1: Crear tag ligero")
        success_tag, tag_output = self.simulador.ejecutar_comando_git(
            "git tag v1.0", repo_dir
        )

        if success_tag:
            print("✅ Tag ligero v1.0 creado")

            # Crear tag anotado
            print("\n🔧 PASO 2: Crear tag anotado")
            success_annotated, annotated_output = self.simulador.ejecutar_comando_git(
                'git tag -a v1.1 -m "Version 1.1 with new features"', repo_dir
            )

            if success_annotated:
                print("✅ Tag anotado v1.1 creado")

                # Listar tags
                success_list, list_output = self.simulador.ejecutar_comando_git(
                    "git tag", repo_dir
                )
                if success_list:
                    print(f"\n📋 Tags existentes:")
                    print(list_output.strip())

                # Mostrar información de tag anotado
                success_show, show_output = self.simulador.ejecutar_comando_git(
                    "git show v1.1", repo_dir
                )
                if success_show:
                    print(f"\n📊 Información del tag v1.1:")
                    # Mostrar solo las primeras líneas para no saturar
                    lines = show_output.strip().split("\n")[:10]
                    print("\n".join(lines))
                    if len(show_output.strip().split("\n")) > 10:
                        print("... (output truncado)")

                return True
            else:
                print(f"❌ Error creando tag anotado: {annotated_output}")
        else:
            print(f"❌ Error creando tag ligero: {tag_output}")

        return False

    def ejercicio_09(self) -> bool:
        """Ejercicio 9: Gitignore y buenas prácticas"""
        print("🎯 Configurando .gitignore y aplicando buenas prácticas...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero los ejercicios anteriores")
            return False

        print("\n📚 TEORÍA:")
        print(".gitignore especifica archivos que Git debe ignorar.")
        print("Importante para evitar archivos temporales, credenciales, etc.")

        repo_dir = self.simulador.current_repo

        # Crear archivos que deberían ser ignorados
        print("\n🔧 PASO 1: Crear archivos que deberían ignorarse")

        # Crear archivos problemáticos
        os.makedirs(os.path.join(repo_dir, "__pycache__"), exist_ok=True)

        files_to_create = [
            ("__pycache__/test.pyc", "compiled python"),
            (".env", "SECRET_KEY=super-secret\nDATABASE_URL=localhost"),
            ("config.log", "log file content"),
            ("temp.tmp", "temporary file"),
        ]

        for filename, content in files_to_create:
            filepath = os.path.join(repo_dir, filename)
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)

        # Mostrar estado antes de .gitignore
        success_status, status_output = self.simulador.ejecutar_comando_git(
            "git status", repo_dir
        )
        if success_status:
            print(f"📊 Estado antes de .gitignore (muchos archivos not tracked):")
            print(status_output.strip())

        # Crear .gitignore
        print("\n🔧 PASO 2: Crear archivo .gitignore")
        gitignore_path = os.path.join(repo_dir, ".gitignore")
        gitignore_content = """# Python
__pycache__/
*.py[cod]
*.pyc
*.pyo
*.pyd
.Python
*.so

# Environment variables
.env
.venv
env/
venv/

# Logs
*.log
logs/

# Temporary files
*.tmp
*.temp
.tmp/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Build artifacts
build/
dist/
*.egg-info/
"""

        with open(gitignore_path, "w", encoding="utf-8") as f:
            f.write(gitignore_content)

        print("✅ Archivo .gitignore creado")

        # Mostrar estado después de .gitignore
        success_status2, status_output2 = self.simulador.ejecutar_comando_git(
            "git status", repo_dir
        )
        if success_status2:
            print(f"\n📊 Estado después de .gitignore (archivos filtrados):")
            print(status_output2.strip())

        # Agregar .gitignore al repositorio
        print("\n🔧 PASO 3: Commitear .gitignore")
        self.simulador.ejecutar_comando_git("git add .gitignore", repo_dir)
        success_commit, _ = self.simulador.ejecutar_comando_git(
            'git commit -m "Add comprehensive .gitignore"', repo_dir
        )

        if success_commit:
            print("✅ .gitignore commiteado exitosamente")

            # Verificar que archivos siguen siendo ignorados
            success_status3, status_output3 = self.simulador.ejecutar_comando_git(
                "git status", repo_dir
            )
            if success_status3 and "working tree clean" in status_output3:
                print("✅ Archivos siendo ignorados correctamente")
                return True
            else:
                print("⚠️  .gitignore funcionando, pero hay otros cambios pendientes")
                return True
        else:
            print("❌ Error commiteando .gitignore")

        return False

    def ejercicio_10(self) -> bool:
        """Ejercicio 10: Flujo de trabajo completo"""
        print("🎯 Ejecutando flujo de trabajo completo...")

        if not self.simulador.current_repo:
            print("❌ Necesitas completar primero los ejercicios anteriores")
            return False

        print("\n📚 TEORÍA:")
        print("Simulación de flujo de trabajo real con feature branch.")
        print("Incluye: branch → develop → test → merge → tag → cleanup")

        repo_dir = self.simulador.current_repo

        # Paso 1: Crear feature branch
        print("\n🔧 PASO 1: Crear feature branch para nueva funcionalidad")
        success_branch, _ = self.simulador.ejecutar_comando_git(
            "git checkout -b feature/calculator", repo_dir
        )

        if success_branch:
            print("✅ Feature branch creado")

            # Paso 2: Desarrollar funcionalidad
            print("\n🔧 PASO 2: Desarrollar nueva funcionalidad")
            calc_file = os.path.join(repo_dir, "calculator.py")
            calc_content = '''"""
Calculadora básica para demostrar flujo de Git
"""

class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

if __name__ == "__main__":
    calc = Calculator()
    print("Calculator ready!")
    print(f"2 + 3 = {calc.add(2, 3)}")
'''

            with open(calc_file, "w", encoding="utf-8") as f:
                f.write(calc_content)

            # Commits progresivos
            commits = [
                ("calculator.py", "Add Calculator class with basic operations"),
                ("calculator.py", "Add division with zero check"),
                ("calculator.py", "Add example usage in main"),
            ]

            for filename, message in commits:
                self.simulador.ejecutar_comando_git(f"git add {filename}", repo_dir)
                success_commit, _ = self.simulador.ejecutar_comando_git(
                    f'git commit -m "{message}"', repo_dir
                )
                if success_commit:
                    print(f"✅ Commit: {message}")

            # Paso 3: Merge a main
            print("\n🔧 PASO 3: Merge feature a main")
            self.simulador.ejecutar_comando_git("git checkout main", repo_dir)
            success_merge, _ = self.simulador.ejecutar_comando_git(
                "git merge --no-ff feature/calculator", repo_dir
            )

            if success_merge:
                print("✅ Feature merged exitosamente")

                # Paso 4: Crear tag de release
                print("\n🔧 PASO 4: Crear tag de release")
                success_tag, _ = self.simulador.ejecutar_comando_git(
                    'git tag -a v2.0 -m "Release v2.0: Add Calculator functionality"',
                    repo_dir,
                )

                if success_tag:
                    print("✅ Tag v2.0 creado")

                    # Paso 5: Cleanup
                    print("\n🔧 PASO 5: Limpiar branches completados")
                    success_delete, _ = self.simulador.ejecutar_comando_git(
                        "git branch -d feature/calculator", repo_dir
                    )

                    if success_delete:
                        print("✅ Feature branch eliminado")

                    # Mostrar estado final
                    print("\n📊 ESTADO FINAL DEL PROYECTO:")

                    # Historial
                    success_log, log_output = self.simulador.ejecutar_comando_git(
                        "git log --oneline --graph", repo_dir
                    )
                    if success_log:
                        print("📜 Historial:")
                        print(log_output.strip())

                    # Tags
                    success_tags, tags_output = self.simulador.ejecutar_comando_git(
                        "git tag", repo_dir
                    )
                    if success_tags:
                        print(
                            f"\n🏷️  Tags: {tags_output.strip().replace(chr(10), ', ')}"
                        )

                    # Branches
                    success_branches, branches_output = (
                        self.simulador.ejecutar_comando_git("git branch", repo_dir)
                    )
                    if success_branches:
                        print(f"\n🌿 Branches: {branches_output.strip()}")

                    # Archivos en proyecto
                    files = [
                        f
                        for f in os.listdir(repo_dir)
                        if os.path.isfile(os.path.join(repo_dir, f))
                    ]
                    print(f"\n📁 Archivos en proyecto: {', '.join(files)}")

                    print("\n🎉 ¡Flujo de trabajo completo ejecutado exitosamente!")
                    return True

        return False

    def ejecutar_todos_ejercicios(self):
        """Ejecutar todos los ejercicios secuencialmente"""
        print("\n🚀 Ejecutando todos los ejercicios...")

        for i in range(1, len(self.ejercicios) + 1):
            print(f"\n{'='*60}")
            self.ejecutar_ejercicio(i)

            if i not in self.simulador.ejercicios_completados:
                print(f"❌ Ejercicio {i} falló. Deteniendo ejecución automática.")
                break
        else:
            print(f"\n🎉 ¡TODOS LOS EJERCICIOS COMPLETADOS EXITOSAMENTE!")
            print(
                f"📊 {len(self.simulador.ejercicios_completados)}/{len(self.ejercicios)} ejercicios completados"
            )

    def verificar_configuracion_git(self):
        """Verificar que Git está configurado correctamente"""
        print("\n🔍 VERIFICANDO CONFIGURACIÓN DE GIT")
        print("=" * 50)

        if not self.simulador.verificar_git_instalado():
            print("❌ Git no está instalado")
            print("📥 Instalar desde: https://git-scm.com")
            return

        success, output = self.simulador.ejecutar_comando_git("git --version")
        if success:
            print(f"✅ Git instalado: {output.strip()}")

        # Verificar configuración
        configs = {
            "user.name": "Nombre de usuario",
            "user.email": "Email del usuario",
            "core.editor": "Editor por defecto",
        }

        print("\n🔧 Configuración actual:")
        for key, description in configs.items():
            success, value = self.simulador.ejecutar_comando_git(
                f"git config --global {key}"
            )
            if success and value.strip():
                print(f"  ✅ {description}: {value.strip()}")
            else:
                print(f"  ⚠️  {description}: No configurado")
                print(f"     Configurar con: git config --global {key} 'valor'")

    def limpiar_workspace(self):
        """Limpiar workspace temporal"""
        if self.simulador.workspace and os.path.exists(self.simulador.workspace):
            try:
                shutil.rmtree(self.simulador.workspace)
                print(f"✅ Workspace temporal limpiado: {self.simulador.workspace}")
                self.simulador.workspace = None
                self.simulador.current_repo = None
                self.simulador.ejercicios_completados.clear()
            except Exception as e:
                print(f"❌ Error limpiando workspace: {str(e)}")
        else:
            print("📁 No hay workspace temporal para limpiar")

    def generar_reporte_progreso(self) -> Dict:
        """Generar reporte de progreso"""
        return {
            "modulo": "05-git-basico",
            "ejercicios_totales": len(self.ejercicios),
            "ejercicios_completados": len(self.simulador.ejercicios_completados),
            "porcentaje_completitud": (
                len(self.simulador.ejercicios_completados) / len(self.ejercicios)
            )
            * 100,
            "ejercicios_pendientes": [
                f"{i}. {self.ejercicios[i-1]}"
                for i in range(1, len(self.ejercicios) + 1)
                if i not in self.simulador.ejercicios_completados
            ],
            "timestamp": datetime.now().isoformat(),
            "git_disponible": self.simulador.verificar_git_instalado(),
        }


def main():
    """Función principal del sistema de ejercicios"""
    ejercicios = EjerciciosGit()

    while True:
        try:
            ejercicios.mostrar_menu()

            opcion = input("\n🎯 Selecciona una opción (0-13): ").strip()

            if opcion == "0":
                print("\n👋 ¡Hasta luego! Sigue practicando Git.")
                # Limpiar antes de salir
                ejercicios.limpiar_workspace()
                break
            elif opcion in [str(i) for i in range(1, 11)]:
                ejercicios.ejecutar_ejercicio(int(opcion))
            elif opcion == "11":
                ejercicios.ejecutar_todos_ejercicios()
            elif opcion == "12":
                ejercicios.verificar_configuracion_git()
            elif opcion == "13":
                ejercicios.limpiar_workspace()
            else:
                print("❌ Opción inválida. Intenta de nuevo.")

            input("\n📱 Presiona ENTER para continuar...")

        except KeyboardInterrupt:
            print("\n\n👋 Programa interrumpido por el usuario.")
            ejercicios.limpiar_workspace()
            break
        except Exception as e:
            print(f"\n❌ Error inesperado: {str(e)}")
            input("📱 Presiona ENTER para continuar...")


if __name__ == "__main__":
    main()
