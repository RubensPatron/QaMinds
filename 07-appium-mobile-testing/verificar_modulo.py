#!/usr/bin/env python3
"""
Sistema de verificación del Módulo 7: Appium Mobile Testing
Verifica que todos los componentes y ejercicios estén implementados correctamente
"""

import os
import sys
import json
import subprocess
import importlib.util
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple, Optional


class VerificadorModulo7:
    """
    Sistema completo de verificación para el módulo de Appium
    """
    
    def __init__(self):
        self.modulo_dir = Path(__file__).parent
        self.ejercicios_script = self.modulo_dir / "ejercicios_appium.py"
        self.readme_file = self.modulo_dir / "README.md"
        self.resultados = {
            "verificaciones_pasadas": 0,
            "verificaciones_totales": 0,
            "errores": [],
            "warnings": [],
            "detalles": {}
        }
    
    def ejecutar_verificacion_completa(self) -> Dict:
        """Ejecutar todas las verificaciones del módulo"""
        print("🔍 Iniciando verificación completa del Módulo 7: Appium Mobile Testing")
        print("=" * 80)
        
        verificaciones = [
            ("📁 Estructura de archivos", self._verificar_estructura_archivos),
            ("📖 Contenido del README", self._verificar_readme),
            ("🐍 Script de ejercicios", self._verificar_script_ejercicios),
            ("🏗️ Clases principales", self._verificar_clases_principales),
            ("📱 Ejercicios implementados", self._verificar_ejercicios),
            ("🔧 Configuraciones Appium", self._verificar_configuraciones),
            ("🎯 Funcionalidad completa", self._verificar_funcionalidad),
            ("📚 Contenido educativo", self._verificar_contenido_educativo),
            ("🔗 Dependencias móviles", self._verificar_dependencias),
            ("✅ Verificación final", self._verificar_completitud_modulo)
        ]
        
        for nombre, verificacion in verificaciones:
            print(f"\n{nombre}")
            print("-" * 50)
            
            try:
                exito = verificacion()
                if exito:
                    print(f"✅ {nombre}: PASÓ")
                    self.resultados["verificaciones_pasadas"] += 1
                else:
                    print(f"❌ {nombre}: FALLÓ")
                
                self.resultados["verificaciones_totales"] += 1
                
            except Exception as e:
                print(f"💥 {nombre}: ERROR - {str(e)}")
                self.resultados["errores"].append(f"{nombre}: {str(e)}")
                self.resultados["verificaciones_totales"] += 1
        
        return self._generar_reporte_final()
    
    def _verificar_estructura_archivos(self) -> bool:
        """Verificar que todos los archivos necesarios existen"""
        archivos_requeridos = [
            "README.md",
            "ejercicios_appium.py", 
            "verificar_modulo.py"
        ]
        
        archivos_encontrados = []
        archivos_faltantes = []
        
        for archivo in archivos_requeridos:
            archivo_path = self.modulo_dir / archivo
            if archivo_path.exists():
                archivos_encontrados.append(archivo)
                print(f"  ✅ {archivo} - Encontrado")
            else:
                archivos_faltantes.append(archivo)
                print(f"  ❌ {archivo} - Faltante")
        
        # Verificar archivos opcionales
        archivos_opcionales = [
            "examples/",
            "docs/", 
            "templates/",
            "MODULO_COMPLETADO.md"
        ]
        
        for archivo in archivos_opcionales:
            archivo_path = self.modulo_dir / archivo
            if archivo_path.exists():
                print(f"  ➕ {archivo} - Encontrado (opcional)")
        
        self.resultados["detalles"]["archivos_encontrados"] = archivos_encontrados
        self.resultados["detalles"]["archivos_faltantes"] = archivos_faltantes
        
        return len(archivos_faltantes) == 0
    
    def _verificar_readme(self) -> bool:
        """Verificar contenido del README"""
        if not self.readme_file.exists():
            print("  ❌ README.md no existe")
            return False
        
        try:
            with open(self.readme_file, 'r', encoding='utf-8') as f:
                contenido = f.read()
        except Exception as e:
            print(f"  ❌ Error leyendo README: {str(e)}")
            return False
        
        # Secciones requeridas en el README
        secciones_requeridas = [
            "# Módulo 7: Appium - Mobile Testing Automation",
            "## Objetivos",
            "## Contenido", 
            "## Ejercicios",
            "## 🏗️ Arquitectura de Appium",
            "## 📋 Configuración Requerida",
            "## 🎯 Desired Capabilities",
            "## 🔍 Estrategias de Localización",
            "## ✋ Gestos Táctiles",
            "## 🏗️ Page Object Model",
            "## 🔄 Contextos y WebViews",
            "## 🎮 Testing de Aplicaciones",
            "## 🔧 Integración con Pytest",
            "## 📊 Testing Paralelo"
        ]
        
        secciones_encontradas = []
        secciones_faltantes = []
        
        for seccion in secciones_requeridas:
            if seccion in contenido:
                secciones_encontradas.append(seccion)
                print(f"  ✅ {seccion}")
            else:
                secciones_faltantes.append(seccion)
                print(f"  ❌ {seccion}")
        
        # Verificar palabras clave de Appium
        palabras_clave = [
            "Appium", "Android", "iOS", "WebDriver", "localizadores",
            "gestos", "Page Object", "contextos", "WebView", "pytest",
            "paralelización", "capabilities", "UiAutomator2", "XCUITest"
        ]
        
        palabras_encontradas = []
        for palabra in palabras_clave:
            if palabra.lower() in contenido.lower():
                palabras_encontradas.append(palabra)
        
        print(f"  📊 Palabras clave encontradas: {len(palabras_encontradas)}/{len(palabras_clave)}")
        
        # Verificar ejemplos de código
        ejemplos_codigo = contenido.count("```python") >= 15
        print(f"  🐍 Ejemplos de código: {'✅' if ejemplos_codigo else '❌'}")
        
        self.resultados["detalles"]["readme"] = {
            "secciones_encontradas": len(secciones_encontradas),
            "secciones_faltantes": len(secciones_faltantes),
            "palabras_clave": len(palabras_encontradas),
            "ejemplos_codigo": ejemplos_codigo
        }
        
        return (len(secciones_faltantes) == 0 and 
                len(palabras_encontradas) >= 10 and 
                ejemplos_codigo)
    
    def _verificar_script_ejercicios(self) -> bool:
        """Verificar script de ejercicios de Appium"""
        if not self.ejercicios_script.exists():
            print("  ❌ ejercicios_appium.py no existe")
            return False
        
        try:
            with open(self.ejercicios_script, 'r', encoding='utf-8') as f:
                contenido = f.read()
        except Exception as e:
            print(f"  ❌ Error leyendo script: {str(e)}")
            return False
        
        # Verificar imports de Appium
        imports_requeridos = [
            "import os",
            "import sys", 
            "import json",
            "import subprocess",
            "import tempfile",
            "from pathlib import Path",
            "from typing import Dict"
        ]
        
        imports_encontrados = 0
        for import_stmt in imports_requeridos:
            if import_stmt in contenido:
                imports_encontrados += 1
                print(f"  ✅ {import_stmt}")
        
        print(f"  📊 Imports encontrados: {imports_encontrados}/{len(imports_requeridos)}")
        
        # Verificar elementos específicos de Appium en el código
        elementos_appium = [
            "Appium", "webdriver.Remote", "capabilities", "4723",
            "UiAutomator2", "XCUITest", "AndroidBy", "AppiumBy"
        ]
        
        elementos_encontrados = 0
        for elemento in elementos_appium:
            if elemento in contenido:
                elementos_encontrados += 1
        
        print(f"  📱 Elementos Appium: {elementos_encontrados}/{len(elementos_appium)}")
        
        # Verificar que no hay errores de sintaxis
        try:
            compile(contenido, self.ejercicios_script, 'exec')
            print("  ✅ Sintaxis correcta")
            sintaxis_ok = True
        except SyntaxError as e:
            print(f"  ❌ Error de sintaxis: {str(e)}")
            sintaxis_ok = False
        
        return (imports_encontrados >= 6 and 
                elementos_encontrados >= 5 and 
                sintaxis_ok)
    
    def _verificar_clases_principales(self) -> bool:
        """Verificar que las clases principales están implementadas"""
        try:
            # Cargar el módulo
            spec = importlib.util.spec_from_file_location("ejercicios_appium", self.ejercicios_script)
            if spec is None or spec.loader is None:
                print("  ❌ No se pudo cargar el módulo")
                return False
            
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            clases_requeridas = [
                "SimuladorAppium",
                "EjerciciosAppium"
            ]
            
            clases_encontradas = []
            clases_faltantes = []
            
            for clase in clases_requeridas:
                if hasattr(modulo, clase):
                    clases_encontradas.append(clase)
                    print(f"  ✅ Clase {clase} - Encontrada")
                    
                    # Verificar algunos métodos clave
                    clase_obj = getattr(modulo, clase)
                    if clase == "EjerciciosAppium":
                        metodos_esperados = ["mostrar_menu", "ejecutar_ejercicio", "ejercicio_01"]
                        for metodo in metodos_esperados:
                            if hasattr(clase_obj, metodo):
                                print(f"    ✅ Método {metodo}")
                            else:
                                print(f"    ❌ Método {metodo} faltante")
                                
                else:
                    clases_faltantes.append(clase)
                    print(f"  ❌ Clase {clase} - Faltante")
            
            self.resultados["detalles"]["clases"] = {
                "encontradas": clases_encontradas,
                "faltantes": clases_faltantes
            }
            
            return len(clases_faltantes) == 0
            
        except Exception as e:
            print(f"  ❌ Error verificando clases: {str(e)}")
            return False
    
    def _verificar_ejercicios(self) -> bool:
        """Verificar que todos los ejercicios están implementados"""
        try:
            spec = importlib.util.spec_from_file_location("ejercicios_appium", self.ejercicios_script)
            if spec is None or spec.loader is None:
                return False
            
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            ejercicios_clase = getattr(modulo, "EjerciciosAppium")
            instancia = ejercicios_clase()
            
            ejercicios_implementados = []
            ejercicios_faltantes = []
            
            # Verificar ejercicios del 1 al 8
            for i in range(1, 9):
                metodo_ejercicio = f"ejercicio_{i:02d}"
                if hasattr(instancia, metodo_ejercicio):
                    ejercicios_implementados.append(f"Ejercicio {i}")
                    print(f"  ✅ Ejercicio {i} - Implementado")
                else:
                    ejercicios_faltantes.append(f"Ejercicio {i}")
                    print(f"  ❌ Ejercicio {i} - Faltante")
            
            # Verificar ejercicios especiales
            ejercicios_especiales = [
                "ejecutar_todos_ejercicios",
                "generar_proyecto_completo", 
                "limpiar_workspace"
            ]
            
            for ejercicio in ejercicios_especiales:
                if hasattr(instancia, ejercicio):
                    print(f"  ✅ {ejercicio} - Implementado")
                else:
                    print(f"  ❌ {ejercicio} - Faltante")
            
            print(f"  📊 Ejercicios implementados: {len(ejercicios_implementados)}/8")
            
            self.resultados["detalles"]["ejercicios"] = {
                "implementados": ejercicios_implementados,
                "faltantes": ejercicios_faltantes
            }
            
            return len(ejercicios_faltantes) == 0
            
        except Exception as e:
            print(f"  ❌ Error verificando ejercicios: {str(e)}")
            return False
    
    def _verificar_configuraciones(self) -> bool:
        """Verificar configuraciones específicas de Appium"""
        try:
            with open(self.ejercicios_script, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Buscar configuraciones de Appium
            configuraciones = [
                "APPIUM_HOST", "APPIUM_PORT", "4723",
                "ANDROID_BASE_CAPS", "IOS_BASE_CAPS",
                "platformName", "automationName",
                "UiAutomator2", "XCUITest"
            ]
            
            configs_encontradas = 0
            for config in configuraciones:
                if config in contenido:
                    configs_encontradas += 1
                    print(f"  ✅ {config}")
            
            print(f"  📊 Configuraciones encontradas: {configs_encontradas}/{len(configuraciones)}")
            
            # Buscar herramientas de verificación  
            herramientas = [
                "verificar_herramientas_disponibles",
                "verificar_appium_server",
                "adb", "node", "npm", "appium"
            ]
            
            herramientas_encontradas = 0
            for herramienta in herramientas:
                if herramienta in contenido:
                    herramientas_encontradas += 1
            
            print(f"  🔧 Herramientas verificadas: {herramientas_encontradas}/{len(herramientas)}")
            
            return configs_encontradas >= 6 and herramientas_encontradas >= 4
            
        except Exception as e:
            print(f"  ❌ Error verificando configuraciones: {str(e)}")
            return False
    
    def _verificar_funcionalidad(self) -> bool:
        """Verificar funcionalidad básica del sistema"""
        try:
            # Intentar importar y crear instancia
            spec = importlib.util.spec_from_file_location("ejercicios_appium", self.ejercicios_script)
            if spec is None or spec.loader is None:
                return False
            
            modulo = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(modulo)
            
            # Crear instancia de EjerciciosAppium
            ejercicios_clase = getattr(modulo, "EjerciciosAppium")
            instancia = ejercicios_clase()
            
            print("  ✅ Instancia de EjerciciosAppium creada")
            
            # Verificar que tiene la lista de ejercicios
            if hasattr(instancia, 'ejercicios') and len(instancia.ejercicios) == 8:
                print(f"  ✅ Lista de ejercicios: {len(instancia.ejercicios)} ejercicios")
            else:
                print("  ❌ Lista de ejercicios incorrecta")
                return False
            
            # Verificar SimuladorAppium
            if hasattr(instancia, 'simulador'):
                simulador = instancia.simulador
                print("  ✅ SimuladorAppium integrado")
                
                # Verificar métodos del simulador
                metodos_simulador = [
                    "crear_workspace_temporal",
                    "verificar_herramientas_disponibles", 
                    "verificar_appium_server"
                ]
                
                for metodo in metodos_simulador:
                    if hasattr(simulador, metodo):
                        print(f"    ✅ {metodo}")
                    else:
                        print(f"    ❌ {metodo}")
                        return False
            else:
                print("  ❌ SimuladorAppium no integrado")
                return False
            
            return True
            
        except Exception as e:
            print(f"  ❌ Error verificando funcionalidad: {str(e)}")
            return False
    
    def _verificar_contenido_educativo(self) -> bool:
        """Verificar calidad del contenido educativo"""
        try:
            with open(self.readme_file, 'r', encoding='utf-8') as f:
                readme_contenido = f.read()
            
            with open(self.ejercicios_script, 'r', encoding='utf-8') as f:
                script_contenido = f.read()
            
            # Verificar conceptos de Appium en README
            conceptos_appium = [
                "mobile testing", "automation", "webdriver", "locators",
                "gestures", "touch", "swipe", "tap", "capabilities",
                "android", "ios", "emulator", "simulator", "device"
            ]
            
            conceptos_encontrados = 0
            for concepto in conceptos_appium:
                if concepto.lower() in readme_contenido.lower():
                    conceptos_encontrados += 1
            
            print(f"  📚 Conceptos Appium: {conceptos_encontrados}/{len(conceptos_appium)}")
            
            # Verificar explicaciones educativas en el script
            explicaciones = [
                "TEORÍA:", "Configurando", "Implementando", "paso",
                "ejercicio", "ejemplo", "práctica"
            ]
            
            explicaciones_encontradas = 0
            for explicacion in explicaciones:
                if explicacion.lower() in script_contenido.lower():
                    explicaciones_encontradas += 1
            
            print(f"  🎓 Explicaciones educativas: {explicaciones_encontradas}/{len(explicaciones)}")
            
            # Verificar longitud y detalle del contenido
            palabras_readme = len(readme_contenido.split())
            lineas_script = len(script_contenido.split('\n'))
            
            print(f"  📏 Palabras en README: {palabras_readme}")
            print(f"  📏 Líneas en script: {lineas_script}")
            
            contenido_suficiente = palabras_readme >= 2000 and lineas_script >= 800
            print(f"  📊 Contenido suficiente: {'✅' if contenido_suficiente else '❌'}")
            
            return (conceptos_encontrados >= 10 and 
                   explicaciones_encontradas >= 5 and
                   contenido_suficiente)
            
        except Exception as e:
            print(f"  ❌ Error verificando contenido educativo: {str(e)}")
            return False
    
    def _verificar_dependencias(self) -> bool:
        """Verificar dependencias móviles mencionadas"""
        try:
            with open(self.readme_file, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Dependencias de Appium que deben estar mencionadas
            dependencias = [
                "appium-python-client",
                "selenium", 
                "pytest",
                "Android SDK",
                "Node.js",
                "npm", 
                "adb",
                "UiAutomator2",
                "XCUITest"
            ]
            
            dependencias_encontradas = 0
            for dep in dependencias:
                if dep in contenido:
                    dependencias_encontradas += 1
                    print(f"  ✅ {dep}")
            
            print(f"  📦 Dependencias documentadas: {dependencias_encontradas}/{len(dependencias)}")
            
            # Verificar comandos de instalación
            comandos_instalacion = [
                "npm install", "pip install", "appium driver install"
            ]
            
            comandos_encontrados = 0
            for comando in comandos_instalacion:
                if comando in contenido:
                    comandos_encontrados += 1
                    print(f"  ✅ {comando}")
            
            print(f"  ⚙️ Comandos de instalación: {comandos_encontrados}/{len(comandos_instalacion)}")
            
            return (dependencias_encontradas >= 7 and 
                   comandos_encontrados >= 2)
            
        except Exception as e:
            print(f"  ❌ Error verificando dependencias: {str(e)}")
            return False
    
    def _verificar_completitud_modulo(self) -> bool:
        """Verificación final de completitud del módulo"""
        print("  🎯 Realizando verificación final...")
        
        # Calcular puntuación total
        puntuacion_maxima = self.resultados["verificaciones_totales"] - 1  # -1 por esta verificación
        puntuacion_actual = self.resultados["verificaciones_pasadas"]
        
        if puntuacion_maxima > 0:
            porcentaje = (puntuacion_actual / puntuacion_maxima) * 100
        else:
            porcentaje = 0
        
        print(f"  📊 Puntuación: {puntuacion_actual}/{puntuacion_maxima} ({porcentaje:.1f}%)")
        
        # Criterios de completitud
        completitud_requisitos = [
            (porcentaje >= 80, "Puntuación general >= 80%"),
            (len(self.resultados["errores"]) == 0, "Sin errores críticos"),
            (self.readme_file.exists(), "README existe"),
            (self.ejercicios_script.exists(), "Script de ejercicios existe")
        ]
        
        requisitos_cumplidos = 0
        for cumplido, descripcion in completitud_requisitos:
            if cumplido:
                print(f"  ✅ {descripcion}")
                requisitos_cumplidos += 1
            else:
                print(f"  ❌ {descripcion}")
        
        modulo_completo = requisitos_cumplidos == len(completitud_requisitos)
        
        if modulo_completo:
            self._crear_archivo_completado()
        
        return modulo_completo
    
    def _crear_archivo_completado(self):
        """Crear archivo de módulo completado"""
        fecha_completado = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        contenido_completado = f"""# ✅ Módulo 7: Appium Mobile Testing - COMPLETADO

## 📊 Estado del Módulo
- ✅ **Estado**: COMPLETADO  
- 📅 **Fecha de completado**: {fecha_completado}
- 🎯 **Puntuación**: {self.resultados['verificaciones_pasadas']}/{self.resultados['verificaciones_totales']}

## 📋 Componentes Verificados

### ✅ Estructura de Archivos
- README.md completo con documentación de Appium
- ejercicios_appium.py con 8 ejercicios interactivos  
- verificar_modulo.py con sistema de verificación

### ✅ Sistema de Ejercicios
1. **Configuración y Setup de Appium** - Entorno completo
2. **Localizadores Móviles** - Android e iOS
3. **Gestos Táctiles** - Interacciones avanzadas
4. **Page Object Model** - Arquitectura escalable
5. **Contextos y WebViews** - Apps híbridas
6. **Testing Multiplataforma** - Android/iOS  
7. **Integración con Pytest** - Framework profesional
8. **Paralelización** - Testing distribuido

### ✅ Contenido Educativo
- Teoría completa de Appium
- Ejemplos de código prácticos
- Configuraciones de capabilities
- Estrategias de localización
- Implementación de gestos
- Best practices móviles

### ✅ Características Implementadas
- 📱 Configuración completa de Appium Server
- 🔧 Verificación de herramientas (ADB, Node.js, NPM)
- 🎯 Desired Capabilities para Android e iOS
- 🔍 Localizadores multiplataforma 
- ✋ Sistema completo de gestos táctiles
- 🏗️ Page Object Model para móviles
- 🔄 Manejo de contextos nativos y WebView
- 🧪 Integración con Pytest framework
- 🚀 Testing paralelo y distribuido
- 📊 Reportes y monitoreo

## 🎓 Objetivos de Aprendizaje Cubiertos

### Conocimientos Técnicos
- ✅ Arquitectura de Appium y WebDriver
- ✅ Configuración de entornos móviles
- ✅ Estrategias de localización efectivas
- ✅ Implementación de gestos táctiles
- ✅ Testing de apps nativas, híbridas y web
- ✅ Page Object Pattern para móviles
- ✅ Manejo de contextos y WebViews
- ✅ Testing multiplataforma (Android/iOS)

### Habilidades Prácticas
- ✅ Setup de Android SDK y Appium Server
- ✅ Debugging de aplicaciones móviles
- ✅ Automatización de flujos complejos
- ✅ Optimización de performance
- ✅ Testing paralelo y escalabilidad
- ✅ Integración con CI/CD
- ✅ Troubleshooting de issues móviles

## 🔧 Herramientas y Tecnologías

### Frameworks y Libraries
- appium-python-client 2.11.1
- selenium 4.15.0
- pytest 7.4.0 
- pytest-xdist 3.3.1
- pytest-html 4.0.2

### Herramientas de Desarrollo
- Android SDK y ADB
- Node.js y NPM
- Appium Server y Drivers
- UiAutomator2 (Android)
- XCUITest (iOS)

### Plataformas Soportadas
- Android (emuladores y dispositivos reales)
- iOS (simuladores y dispositivos reales)  
- Web móvil (Chrome/Safari)
- Aplicaciones híbridas

## 🎯 Aplicación Práctica

Este módulo prepara para:
- Mobile Testing Engineer roles
- QA Automation en equipos móviles  
- Implementación de pipelines móviles
- Testing de aplicaciones cross-platform
- Optimización de suites de pruebas móviles

## 📚 Próximos Pasos Sugeridos

1. **Práctica con Apps Reales**: Aplicar conocimientos en proyectos reales
2. **CI/CD Integration**: Integrar tests móviles en pipelines  
3. **Performance Testing**: Agregar métricas de performance
4. **Visual Testing**: Implementar comparación visual
5. **Cloud Testing**: Usar servicios como Sauce Labs/BrowserStack

## 🌟 Valor Educativo

- **Cobertura Completa**: Todos los aspectos de Appium cubiertos
- **Ejercicios Progresivos**: Desde básico hasta avanzado
- **Ejemplos Prácticos**: Código real y funcional
- **Best Practices**: Patrones profesionales implementados
- **Troubleshooting**: Manejo de problemas comunes

---

**🎉 ¡Felicitaciones!** Has completado exitosamente el Módulo 7 de Appium Mobile Testing.
Ahora tienes las habilidades para automatizar testing móvil de manera profesional.

**Verificado automáticamente el**: {fecha_completado}
"""
        
        archivo_completado = self.modulo_dir / "MODULO_COMPLETADO.md"
        with open(archivo_completado, 'w', encoding='utf-8') as f:
            f.write(contenido_completado)
        
        print(f"  ✅ Archivo de completado creado: {archivo_completado}")
    
    def _generar_reporte_final(self) -> Dict:
        """Generar reporte final de verificación"""
        porcentaje_exito = (self.resultados["verificaciones_pasadas"] / 
                           self.resultados["verificaciones_totales"] * 100) if self.resultados["verificaciones_totales"] > 0 else 0
        
        print(f"\n{'='*80}")
        print("📋 REPORTE FINAL DE VERIFICACIÓN - MÓDULO 7: APPIUM")
        print(f"{'='*80}")
        print(f"✅ Verificaciones pasadas: {self.resultados['verificaciones_pasadas']}")
        print(f"📊 Verificaciones totales: {self.resultados['verificaciones_totales']}")
        print(f"📈 Porcentaje de éxito: {porcentaje_exito:.1f}%")
        print(f"❌ Errores encontrados: {len(self.resultados['errores'])}")
        print(f"⚠️  Warnings: {len(self.resultados['warnings'])}")
        
        if self.resultados['errores']:
            print(f"\n❌ Errores:")
            for error in self.resultados['errores']:
                print(f"  • {error}")
        
        if self.resultados['warnings']:
            print(f"\n⚠️  Warnings:")
            for warning in self.resultados['warnings']:
                print(f"  • {warning}")
        
        # Estado general
        if porcentaje_exito >= 80:
            estado = "✅ MÓDULO COMPLETADO"
            mensaje = "¡El módulo de Appium está listo para usar!"
        elif porcentaje_exito >= 60:
            estado = "⚠️ MÓDULO PARCIALMENTE COMPLETO"  
            mensaje = "El módulo necesita algunas mejoras antes de estar completo."
        else:
            estado = "❌ MÓDULO INCOMPLETO"
            mensaje = "El módulo requiere trabajo adicional significativo."
        
        print(f"\n🎯 {estado}")
        print(f"💬 {mensaje}")
        
        # Agregar al reporte
        self.resultados["porcentaje_exito"] = porcentaje_exito
        self.resultados["estado"] = estado
        self.resultados["mensaje"] = mensaje
        self.resultados["timestamp"] = datetime.now().isoformat()
        
        return self.resultados


def main():
    """Función principal de verificación"""
    print("🔍 Verificador del Módulo 7: Appium Mobile Testing")
    print("=" * 60)
    
    verificador = VerificadorModulo7()
    resultados = verificador.ejecutar_verificacion_completa()
    
    # Guardar resultados
    reporte_path = Path(__file__).parent / "reporte_verificacion.json"
    with open(reporte_path, 'w', encoding='utf-8') as f:
        json.dump(resultados, f, indent=2, ensure_ascii=False)
    
    print(f"\n📄 Reporte guardado en: {reporte_path}")
    
    # Return code para scripts automatizados
    return 0 if resultados["porcentaje_exito"] >= 80 else 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)