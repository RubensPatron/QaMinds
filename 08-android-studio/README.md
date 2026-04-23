# 📱 Módulo 8: Android Studio - Desarrollo y Testing Avanzado ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Configuración completa para desarrollo móvil.
> **Progreso del Curso**: 8/8 módulos principales | 🎯 ¡Curso básico completado!

## 📖 Objetivos

Al completar este módulo, podrás:
- ✅ Dominar Android Studio para desarrollo y testing
- ✅ Configurar entornos de desarrollo móvil completos
- ✅ Crear y gestionar emuladores Android (AVDs)
- ✅ Utilizar herramientas de debugging y profiling
- ✅ Implementar Layout Inspector y UI Automator
- ✅ Configurar instrumentación avanzada
- ✅ Integrar con Firebase Test Lab
- ✅ Optimizar performance de aplicaciones
- ✅ Conectar con herramientas de testing automatizado
- ✅ Diagnosticar y resolver problemas de desarrollo

## 📋 Configuración Inicial

✅ **Si ejecutaste `python setup_inicial.py`, el entorno base está listo!**

**Para verificar tu configuración:**
```bash
# 🆕 Verificar ambiente virtual automáticamente
python init_module.py

# Verificar Java (necesario para Android)
java -version
```

**⚠️ Nota**: Android Studio debe instalarse por separado desde:
https://developer.android.com/studio

## Contenido

Este módulo cubre los siguientes temas:
- Instalación y configuración completa de Android Studio
- Android SDK Manager y herramientas de desarrollo
- Creación y gestión de Android Virtual Devices (AVDs)
- Configuración de dispositivos reales para testing
- Debugging avanzado y análisis de performance
- Layout Inspector para análisis de UI
- UI Automator Viewer para testing
- Instrumentación y profiling de aplicaciones
- Firebase Test Lab y cloud testing
- Integración con Appium y herramientas de testing

## Ejercicios

El módulo incluye 8 ejercicios prácticos progresivos:
1. **Instalación y Setup** - Configuración completa del entorno
2. **Android SDK Manager** - Gestión de herramientas y APIs
3. **AVD Management** - Emuladores y configuraciones
4. **Device Configuration** - Dispositivos reales y debugging
5. **Debugging Tools** - Herramientas de análisis avanzado
6. **UI Analysis** - Layout Inspector y UI Automator
7. **Performance Profiling** - Optimización y monitoreo
8. **Testing Integration** - Conexión con frameworks de testing

## Ejemplos

Se incluyen ejemplos completos de configuración:
- `android-studio-setup.py` - Setup automatizado completo
- `avd-manager-demo.py` - Gestión de emuladores
- `device-debugging.py` - Configuración de debugging
- `ui-testing-integration.py` - Integración con testing

## 🏗️ Arquitectura de Android Studio

### Componentes Principales

```
📱 Android Studio IDE ←→ 🛠️ Android SDK ←→ 🤖 AVD/Devices
         ↓                    ↓                   ↓
   Editor & Tools        Build Tools         Test Targets
   (Development)        (Compilation)       (Execution)
```

- **📱 Android Studio**: IDE completo con editor, debugging y profiling
- **🛠️ Android SDK**: Herramientas, APIs y librerías de desarrollo
- **🤖 AVD/Devices**: Emuladores virtuales y dispositivos reales
- **📋 Build System**: Gradle, compilación y packaging
- **🧪 Testing Tools**: Instrumentación, UI testing y profiling

## 📋 Instalación y Configuración

### System Requirements
```bash
# Windows Requirements
- Windows 10/11 (64-bit)
- 8 GB RAM mínimo (16 GB recomendado)
- 4 GB de espacio libre (más para SDK)
- Resolución 1280 x 800 mínimo

# Proceso de Instalación
1. Descargar Android Studio desde developer.android.com
2. Ejecutar instalador con permisos de administrador
3. Seguir Android Studio Setup Wizard
4. Configurar Android SDK location
5. Instalar componentes necesarios
```

### Android SDK Setup
```bash
# SDK Components Esenciales
- Android SDK Platform-Tools (ADB, Fastboot)
- Android SDK Build-Tools (latest)
- Android Emulator
- Intel x86 Emulator Accelerator (HAXM)
- Google APIs Intel x86 Atom System Images

# Variables de Entorno
export ANDROID_HOME=/path/to/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/tools
export PATH=$PATH:$ANDROID_HOME/platform-tools
export PATH=$PATH:$ANDROID_HOME/build-tools/latest
```

### Verificación de Instalación
```bash
# Verificar ADB
adb version
adb devices

# Verificar Emulador
emulator -list-avds

# Verificar Build Tools
gradlew --version
```

## 🎯 Android SDK Manager

### Gestión de Components
```bash
# Instalar via Command Line
sdkmanager "platforms;android-33"
sdkmanager "build-tools;33.0.0"
sdkmanager "system-images;android-33;google_apis;x86_64"

# Listar paquetes disponibles
sdkmanager --list

# Actualizar todos los paquetes
sdkmanager --update
```

### SDK Tools Esenciales
```bash
# Platform Tools
- adb (Android Debug Bridge)
- fastboot (Flashing tool)
- sqlite3 (Database tool)

# Build Tools
- aapt (Android Asset Packaging Tool)
- dx (Dex compiler)
- zipalign (APK optimization)

# Emulator Tools
- emulator (Android Emulator)
- mksdcard (SD card image creator)
```

## 🤖 Android Virtual Devices (AVDs)

### Crear AVD desde Command Line
```bash
# Crear AVD básico
avdmanager create avd \
  --name "Pixel_4_API_33" \
  --package "system-images;android-33;google_apis;x86_64" \
  --device "pixel_4"

# Configuraciones avanzadas
avdmanager create avd \
  --name "Testing_Device" \
  --package "system-images;android-33;google_apis;x86_64" \
  --device "pixel_4" \
  --sdcard 512M \
  --tag google_apis
```

### Gestión de AVDs
```bash
# Listar AVDs
avdmanager list avd

# Iniciar emulador
emulator -avd Pixel_4_API_33

# Iniciar con opciones específicas
emulator -avd Pixel_4_API_33 \
  -netdelay none \
  -netspeed full \
  -gpu swiftshader_indirect
```

### Configuraciones Optimizadas para Testing
```python
# Configuración AVD para Testing
avd_config = {
    "name": "AppiumTester",
    "api_level": 33,
    "target": "google_apis",
    "cpu_arch": "x86_64",
    "device_profile": "pixel_4",
    "ram_size": "4096M",
    "heap_size": "512M",
    "sd_card_size": "512M",
    "hardware_properties": {
        "hw.keyboard": "yes",
        "hw.gpu.enabled": "yes",
        "hw.gpu.mode": "swiftshader_indirect",
        "hw.ramSize": "4096",
        "vm.heapSize": "512"
    }
}
```

## 🔧 Device Configuration

### USB Debugging Setup
```bash
# Habilitar Developer Options
1. Settings → About Phone
2. Tap "Build Number" 7 veces
3. Developer Options → USB Debugging → Enable

# Verificar conexión
adb devices
adb shell getprop ro.build.version.release
```

### Wireless Debugging (Android 11+)
```bash
# Configurar WiFi debugging
adb tcpip 5555
adb connect <device_ip>:5555

# Verificar conexión wireless
adb devices
```

### Device Monitoring
```bash
# Monitoreo básico
adb shell top
adb shell dumpsys meminfo
adb shell dumpsys cpuinfo

# Logs en tiempo real
adb logcat
adb logcat -s "TAG:PRIORITY"
```

## 🔍 Debugging Tools

### Android Debug Bridge (ADB)
```bash
# Comandos esenciales
adb shell                    # Shell interactivo
adb install app.apk          # Instalar aplicación
adb uninstall package.name   # Desinstalar app
adb push local remote        # Copiar archivo a device
adb pull remote local        # Copiar archivo desde device

# Información del sistema
adb shell getprop            # Propiedades del sistema
adb shell dumpsys activity   # Actividades running
adb shell pm list packages   # Paquetes instalados
```

### Logcat Analysis
```bash
# Filtros de Logcat
adb logcat *:E              # Solo errores
adb logcat ActivityManager:I *:S  # Solo ActivityManager Info
adb logcat -c               # Limpiar buffer
adb logcat -f logfile.txt   # Guardar en archivo

# Tags personalizados
adb logcat -s "MyApp:D"     # Solo debug de MyApp
```

### Memory Analysis
```bash
# Análisis de memoria
adb shell dumpsys meminfo <package>
adb shell procrank
adb shell cat /proc/meminfo

# Heap dumps
adb shell am dumpheap <package> /data/local/tmp/heap.dump
adb pull /data/local/tmp/heap.dump
```

## 🎨 Layout Inspector

### Uso del Layout Inspector
```python
# Conexión programática al Layout Inspector
class LayoutInspectorHelper:
    def __init__(self, device_id):
        self.device_id = device_id
    
    def capture_layout(self, package_name):
        """Capturar layout actual"""
        cmd = f"adb -s {self.device_id} exec-out uiautomator dump"
        result = subprocess.run(cmd.split(), capture_output=True, text=True)
        return result.stdout
    
    def find_elements(self, xml_content, resource_id):
        """Encontrar elementos por resource-id"""
        import xml.etree.ElementTree as ET
        root = ET.fromstring(xml_content)
        return root.findall(f".//*[@resource-id='{resource_id}']")
```

### View Hierarchy Analysis
```bash
# Capturar jerarquía de vistas
adb exec-out uiautomator dump
adb pull /sdcard/window_dump.xml

# Información de actividad actual
adb shell dumpsys activity top
```

## 🧪 UI Automator Integration

### UI Automator Viewer
```python
class UIAutomatorHelper:
    def __init__(self):
        self.device = self.get_device()
    
    def get_device(self):
        """Obtener device conectado"""
        import subprocess
        result = subprocess.run(['adb', 'devices'], 
                              capture_output=True, text=True)
        devices = [line.split()[0] for line in result.stdout.split('\n')[1:] 
                  if line.strip() and 'device' in line]
        return devices[0] if devices else None
    
    def dump_ui_hierarchy(self):
        """Capturar jerarquía UI"""
        cmd = ['adb', 'exec-out', 'uiautomator', 'dump']
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout
    
    def find_by_text(self, text):
        """Encontrar elemento por texto"""
        hierarchy = self.dump_ui_hierarchy()
        # Parse XML y buscar elemento
        import xml.etree.ElementTree as ET
        root = ET.fromstring(hierarchy)
        return root.findall(f".//*[@text='{text}']")
```

## 📊 Performance Profiling

### CPU Profiler
```python
def profile_cpu_usage(package_name, duration=30):
    """Profile CPU usage de una app"""
    import subprocess
    
    # Iniciar profiling
    cmd = ['adb', 'shell', 'am', 'profile', 'start', package_name, 
           '/data/local/tmp/profile.trace']
    subprocess.run(cmd)
    
    # Esperar duración especificada
    time.sleep(duration)
    
    # Parar profiling
    cmd = ['adb', 'shell', 'am', 'profile', 'stop', package_name]
    subprocess.run(cmd)
    
    # Obtener archivo de profile
    subprocess.run(['adb', 'pull', '/data/local/tmp/profile.trace'])
```

### Memory Profiler
```python
def analyze_memory(package_name):
    """Analizar uso de memoria"""
    cmd = ['adb', 'shell', 'dumpsys', 'meminfo', package_name]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    lines = result.stdout.split('\n')
    memory_info = {}
    
    for line in lines:
        if 'TOTAL' in line:
            parts = line.split()
            memory_info['total_pss'] = parts[1] if len(parts) > 1 else 0
            break
    
    return memory_info
```

### Network Analysis
```bash
# Monitorear tráfico de red
adb shell tcpdump -i any -w /data/local/tmp/network.pcap

# Análisis de conectividad
adb shell ping google.com
adb shell netstat -an
```

## 🚀 Firebase Test Lab Integration

### Configuración de Firebase Test Lab
```yaml
# firebase-test-config.yml
testSpecification:
  androidTestLoop:
    appApk:
      gcsPath: gs://your-bucket/app-debug.apk
    scenarios:
      - loopTimeout: 30s
        label: "basic-loop"
      - loopTimeout: 60s
        label: "extended-loop"
        
  androidInstrumentationTest:
    appApk:
      gcsPath: gs://your-bucket/app-debug.apk
    testApk:
      gcsPath: gs://your-bucket/app-debug-androidTest.apk
    testRunnerClass: androidx.test.runner.AndroidJUnitRunner
```

### Automated Test Execution
```python
class FirebaseTestLab:
    def __init__(self, project_id):
        self.project_id = project_id
    
    def run_test(self, app_apk, test_apk, device_models):
        """Ejecutar tests en Firebase Test Lab"""
        import subprocess
        
        cmd = [
            'gcloud', 'firebase', 'test', 'android', 'run',
            '--app', app_apk,
            '--test', test_apk,
            '--device-ids', ','.join(device_models),
            '--os-version-ids', '33',
            '--locales', 'en',
            '--orientations', 'portrait'
        ]
        
        return subprocess.run(cmd, capture_output=True, text=True)
```

## 🔗 Appium Integration

### Bridge Android Studio + Appium
```python
class AndroidStudioAppiumBridge:
    def __init__(self):
        self.adb_path = self.find_adb_path()
        self.avd_manager = self.find_avd_manager()
    
    def find_adb_path(self):
        """Encontrar path de ADB"""
        android_home = os.environ.get('ANDROID_HOME')
        if android_home:
            return os.path.join(android_home, 'platform-tools', 'adb')
        return 'adb'  # Asumir que está en PATH
    
    def start_avd_for_testing(self, avd_name):
        """Iniciar AVD optimizado para testing"""
        cmd = [
            'emulator', '-avd', avd_name,
            '-netdelay', 'none',
            '-netspeed', 'full',
            '-gpu', 'swiftshader_indirect',
            '-no-audio',
            '-no-snapshot'
        ]
        return subprocess.Popen(cmd)
    
    def wait_for_device_ready(self, timeout=120):
        """Esperar a que device esté listo"""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            result = subprocess.run([self.adb_path, 'shell', 'getprop', 'sys.boot_completed'],
                                  capture_output=True, text=True)
            if result.stdout.strip() == '1':
                return True
            time.sleep(2)
        
        return False
```

## 🎨 Advanced IDE Features

### Code Templates
```xml
<!-- Live Template for Espresso Test -->
<template name="espresso_test" value="@Test
public void test$METHOD_NAME$() {
    onView(withId(R.id.$VIEW_ID$))
        .check(matches(isDisplayed()))
        .perform(click());
        
    onView(withText(&quot;$EXPECTED_TEXT$&quot;))
        .check(matches(isDisplayed()));
}" />
```

### Custom Run Configurations
```json
{
  "name": "Appium Test Run",
  "type": "ANDROID_TEST_RUN_CONFIGURATION",
  "module": "app",
  "test_runner": "androidx.test.runner.AndroidJUnitRunner",
  "target_selection": "DEVICE",
  "use_gradle": true,
  "extra_options": "-e class com.example.MyTestClass"
}
```

## 📈 Build Optimization

### Gradle Performance
```gradle
// build.gradle optimizations
android {
    compileSdkVersion 33
    
    defaultConfig {
        testInstrumentationRunner "androidx.test.runner.AndroidJUnitRunner"
        
        // Optimize for testing
        testOptions {
            execution 'ANDROIDX_TEST_ORCHESTRATOR'
        }
    }
    
    // Build performance
    dexOptions {
        maxProcessCount 4
        javaMaxHeapSize "4g"
    }
}

// Performance improvements
gradle.projectsEvaluated {
    tasks.withType(JavaCompile) {
        options.compilerArgs << "-Xmx4g"
    }
}
```

### ProGuard Configuration
```pro
# proguard-rules.pro for testing
-keepattributes *Annotation*
-keepclasseswithmembers class * {
    @androidx.test.** <methods>;
}

-keep class androidx.test.** { *; }
-keep class org.junit.** { *; }
```

## 🐛 Troubleshooting Common Issues

### ADB Issues
```bash
# ADB not responding
adb kill-server
adb start-server

# Permission denied
sudo adb devices
chmod +x $ANDROID_HOME/platform-tools/adb

# Device not found
adb devices
lsusb | grep -i android
```

### Emulator Issues
```bash
# Emulator won't start
emulator -list-avds
emulator -avd <name> -verbose

# Performance issues
emulator -avd <name> -gpu host -skin 1080x1920

# HAXM issues (Windows)
sc query intelhaxm
bcdedit /set hypervisorlaunchtype off
```

### Build Issues
```bash
# Gradle sync failed
./gradlew clean
./gradlew build --refresh-dependencies

# SDK issues
sdkmanager --licenses
sdkmanager --update
```

## 📚 Best Practices

### Development Environment
```bash
# Optimal Android Studio settings
- Enable offline mode for faster builds
- Configure proper heap sizes (-Xmx8g)
- Use SSD for Android SDK location
- Configure proper proxy settings if needed
```

### Testing Setup
```python
# Testing environment checklist
testing_checklist = [
    "✅ ADB accessible from command line",
    "✅ AVDs configured with adequate RAM",
    "✅ USB debugging enabled on real devices",
    "✅ Appium server can connect to devices",
    "✅ Build tools updated to latest versions",
    "✅ ProGuard disabled for debug builds",
    "✅ Test runner properly configured",
    "✅ Firebase Test Lab credentials set"
]
```

### Performance Optimization
```gradle
// Optimized gradle.properties
org.gradle.jvmargs=-Xmx8192m -Dfile.encoding=UTF-8
org.gradle.parallel=true
org.gradle.caching=true
org.gradle.daemon=true

android.useAndroidX=true
android.enableJetifier=true
android.enableR8.fullMode=true
```

## 🚀 Próximos Pasos

Una vez completado este módulo, estarás preparado para:
- 📱 Configurar entornos completos de desarrollo móvil
- 🛠️ Gestionar herramientas de Android de forma profesional
- 🧪 Implementar testing automatizado avanzado
- 📊 Realizar análisis de performance profundo
- 🔗 Integrar con pipelines de CI/CD complejos
- 🎯 Optimizar aplicaciones para producción

## 📚 Recursos Adicionales

- [Android Studio Documentation](https://developer.android.com/studio)
- [Android SDK Tools](https://developer.android.com/studio/command-line)
- [Firebase Test Lab](https://firebase.google.com/docs/test-lab)
- [ADB Shell Commands](https://adbshell.com/)

---

**¡Domina Android Studio para desarrollo y testing profesional!** 📱🚀
- Android SDK Manager
- AVD Manager (Android Virtual Device)
- Layout Editor visual
- Debugger integrado
- Emuladores de dispositivos Android

#### Componentes Clave para Testing

1. **Android SDK**: Software Development Kit con APIs y herramientas
2. **Android SDK Platform-Tools**: Herramientas como ADB
3. **Android Emulator**: Emulador de dispositivos virtuales
4. **Android SDK Build-Tools**: Herramientas de compilación
5. **USB Drivers**: Para conectar dispositivos reales

### 🔧 Instalación y Configuración Inicial

#### 1. Requisitos del Sistema

**Windows:**
- Windows 10/11 (64-bit)
- 8 GB RAM mínimo (16 GB recomendado)
- 4 GB de espacio libre (8 GB recomendado)
- Resolución 1280 x 800 mínimo
- Virtualización habilitada en BIOS

**macOS:**
- macOS 10.14 (API level 27) o superior
- 8 GB RAM mínimo
- 4 GB de espacio libre
- Resolución 1280 x 800 mínimo

**Linux:**
- Ubuntu 18.04 LTS o superior
- 8 GB RAM mínimo
- 4 GB de espacio libre
- KVM instalado para emulación

#### 2. Instalación de Android Studio

**Paso a Paso:**

```bash
# Windows (usando Chocolatey)
choco install androidstudio

# macOS (usando Homebrew)
brew install --cask android-studio

# Linux (Ubuntu/Debian)
sudo snap install android-studio --classic

# O descarga manual desde:
# https://developer.android.com/studio
```

**Configuración Inicial:**
1. Ejecutar Android Studio
2. Seguir el Setup Wizard
3. Aceptar licencias de Android SDK
4. Descargar SDK inicial (recomendado)
5. Configurar proxy si es necesario

#### 3. Configuración del SDK Manager

```bash
# Abrir SDK Manager desde Android Studio:
# Tools > SDK Manager

# O desde línea de comandos:
cd $ANDROID_HOME/tools/bin
./sdkmanager --list
./sdkmanager "platforms;android-30" "build-tools;30.0.3"
```

**Paquetes Esenciales:**
- Android SDK Platform (API level 28-33)
- Android SDK Build-Tools (última versión)
- Android Emulator
- Android SDK Platform-Tools
- Intel x86 Emulator Accelerator (HAXM)
- Google APIs (para servicios de Google)

### 📱 Configuración de Android Virtual Devices (AVDs)

#### 1. Crear AVD Básico

**Desde Android Studio:**
1. Tools > AVD Manager
2. "Create Virtual Device"
3. Seleccionar hardware (ej: Pixel 4)
4. Descargar system image (API 30+)
5. Configurar AVD settings
6. Finish y Launch

**Desde Línea de Comandos:**
```bash
# Listar dispositivos disponibles
avdmanager list device

# Crear nuevo AVD
avdmanager create avd -n "TestDevice" -k "system-images;android-30;google_apis;x86_64" -d "pixel_4"

# Listar AVDs creados
avdmanager list avd

# Ejecutar emulador
emulator -avd TestDevice
```

#### 2. Configuración Optimizada para Testing

**AVD Configuration avanzada:**
```bash
# Crear AVD con configuración específica para testing
avdmanager create avd \
    -n "AppiumTestDevice" \
    -k "system-images;android-30;google_apis;x86_64" \
    -d "pixel_4" \
    -c 2048M \
    --force

# Configurar archivo config.ini del AVD
echo "hw.keyboard=yes" >> ~/.android/avd/AppiumTestDevice.avd/config.ini
echo "hw.mainKeys=no" >> ~/.android/avd/AppiumTestDevice.avd/config.ini
echo "hw.ramSize=2048" >> ~/.android/avd/AppiumTestDevice.avd/config.ini
echo "fastboot.chosenSnapshotFile=" >> ~/.android/avd/AppiumTestDevice.avd/config.ini
echo "fastboot.forceChosenSnapshotBoot=no" >> ~/.android/avd/AppiumTestDevice.avd/config.ini
```

#### 3. Múltiples AVDs para Testing

```python
# Script Python para gestionar múltiples AVDs
import subprocess
import os
from pathlib import Path

class AVDManager:
    def __init__(self):
        self.android_home = os.environ.get('ANDROID_HOME')
        self.avdmanager = Path(self.android_home) / "cmdline-tools" / "latest" / "bin" / "avdmanager"
        self.emulator = Path(self.android_home) / "emulator" / "emulator"
        
    def create_test_avds(self):
        """Crear AVDs para diferentes tipos de testing"""
        avd_configs = [
            {
                "name": "Phone_API30_Testing",
                "package": "system-images;android-30;google_apis;x86_64",
                "device": "pixel_4"
            },
            {
                "name": "Tablet_API28_Testing", 
                "package": "system-images;android-28;google_apis;x86_64",
                "device": "pixel_c"
            },
            {
                "name": "Phone_API33_Testing",
                "package": "system-images;android-33;google_apis;x86_64", 
                "device": "pixel_6"
            }
        ]
        
        for config in avd_configs:
            self.create_avd(**config)
            
    def create_avd(self, name, package, device):
        """Crear un AVD individual"""
        cmd = [
            str(self.avdmanager), "create", "avd",
            "-n", name,
            "-k", package,
            "-d", device,
            "--force"
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, input="no\n")
            if result.returncode == 0:
                print(f"✅ AVD '{name}' creado exitosamente")
                self.configure_avd_for_testing(name)
            else:
                print(f"❌ Error creando AVD '{name}': {result.stderr}")
        except Exception as e:
            print(f"❌ Exception creando AVD '{name}': {e}")
            
    def configure_avd_for_testing(self, avd_name):
        """Configurar AVD específicamente para testing automatizado"""
        avd_path = Path.home() / ".android" / "avd" / f"{avd_name}.avd"
        config_path = avd_path / "config.ini"
        
        if config_path.exists():
            # Configuraciones adicionales para testing
            with open(config_path, "a") as f:
                f.write("\n# Testing optimizations\n")
                f.write("hw.keyboard=yes\n")
                f.write("hw.mainKeys=no\n")
                f.write("hw.ramSize=2048\n")
                f.write("vm.heapSize=256\n")
                f.write("disk.dataPartition.size=2048M\n")
                
            print(f"✅ AVD '{avd_name}' configurado para testing")
            
    def list_avds(self):
        """Listar AVDs disponibles"""
        cmd = [str(self.avdmanager), "list", "avd"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout
        
    def start_emulator(self, avd_name, additional_args=None):
        """Iniciar emulador"""
        cmd = [str(self.emulator), "-avd", avd_name]
        
        if additional_args:
            cmd.extend(additional_args)
            
        # Argumentos comunes para testing
        testing_args = [
            "-no-snapshot-save",  # No guardar snapshots
            "-no-snapshot-load",  # No cargar snapshots  
            "-wipe-data",         # Limpiar datos
            "-no-audio",          # Sin audio
            "-gpu", "auto",       # Aceleración GPU automática
        ]
        
        cmd.extend(testing_args)
        
        try:
            process = subprocess.Popen(cmd)
            print(f"🚀 Emulador '{avd_name}' iniciado (PID: {process.pid})")
            return process
        except Exception as e:
            print(f"❌ Error iniciando emulador: {e}")
            return None
```

### 🔌 Configuración de Dispositivos Reales

#### 1. Habilitar Opciones de Desarrollador

**En el dispositivo Android:**
1. Ir a Configuración > Acerca del teléfono
2. Tocar "Número de compilación" 7 veces
3. Volver a Configuración > Opciones de desarrollador
4. Habilitar "Depuración USB"
5. Habilitar "Instalación de apps via USB"

#### 2. Instalar Drivers USB (Windows)

```bash
# Descargar Google USB Driver desde SDK Manager
# O instalar drivers específicos del fabricante:

# Samsung
# https://developer.samsung.com/mobile/android-usb-driver.html

# LG
# http://www.lg.com/us/support/software-firmware

# HTC, Sony, etc.
# Buscar en el sitio web del fabricante
```

#### 3. Verificar Conexión

```bash
# Verificar que ADB detecta el dispositivo
adb devices

# Salida esperada:
# List of devices attached
# ABC123456789    device

# Si aparece "unauthorized":
# 1. Verificar que aparece diálogo en dispositivo
# 2. Tocar "Permitir siempre desde esta PC" 
# 3. Tocar "Permitir"

# Información del dispositivo
adb shell getprop ro.build.version.release  # Versión Android
adb shell getprop ro.product.model          # Modelo
adb shell getprop ro.product.manufacturer   # Fabricante
```

### 🔗 Integración con Appium

#### 1. Configuración de Variables de Entorno

**Windows (PowerShell):**
```powershell
# Configurar ANDROID_HOME
$env:ANDROID_HOME = "C:\Users\$env:USERNAME\AppData\Local\Android\Sdk"
[Environment]::SetEnvironmentVariable("ANDROID_HOME", $env:ANDROID_HOME, "User")

# Agregar herramientas al PATH
$newPath = $env:PATH + ";" + "$env:ANDROID_HOME\platform-tools" + ";" + "$env:ANDROID_HOME\tools" + ";" + "$env:ANDROID_HOME\emulator"
[Environment]::SetEnvironmentVariable("PATH", $newPath, "User")
```

**macOS/Linux (Bash):**
```bash
# Agregar al ~/.bashrc o ~/.zshrc
export ANDROID_HOME="$HOME/Android/Sdk"
export PATH="$PATH:$ANDROID_HOME/platform-tools:$ANDROID_HOME/tools:$ANDROID_HOME/emulator"

# Aplicar cambios
source ~/.bashrc
```

#### 2. Verificación de la Configuración

```python
# Script de verificación completa
import os
import subprocess
import json
from pathlib import Path

class AndroidSetupVerifier:
    def __init__(self):
        self.android_home = os.environ.get('ANDROID_HOME')
        self.results = {}
        
    def verify_installation(self):
        """Verificar instalación completa de Android"""
        print("🔍 Verificando configuración de Android...")
        
        self.check_android_home()
        self.check_sdk_tools()
        self.check_platform_tools()
        self.check_emulator()
        self.check_avds()
        self.check_devices()
        
        self.show_results()
        
    def check_android_home(self):
        """Verificar ANDROID_HOME"""
        if self.android_home and Path(self.android_home).exists():
            self.results['ANDROID_HOME'] = {
                'status': '✅',
                'path': self.android_home,
                'message': 'Configurado correctamente'
            }
        else:
            self.results['ANDROID_HOME'] = {
                'status': '❌',
                'path': self.android_home or 'No configurado',
                'message': 'ANDROID_HOME no configurado o directorio no existe'
            }
            
    def check_sdk_tools(self):
        """Verificar SDK tools"""
        if self.android_home:
            tools_path = Path(self.android_home) / "cmdline-tools"
            if tools_path.exists():
                self.results['SDK Tools'] = {
                    'status': '✅',
                    'message': 'SDK tools encontrados'
                }
            else:
                self.results['SDK Tools'] = {
                    'status': '⚠️',
                    'message': 'SDK tools no encontrados, instalar desde SDK Manager'
                }
                
    def check_platform_tools(self):
        """Verificar platform-tools (ADB)"""
        try:
            result = subprocess.run(['adb', 'version'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                version = result.stdout.split('\n')[0]
                self.results['ADB'] = {
                    'status': '✅',
                    'message': f'ADB funcionando: {version}'
                }
            else:
                self.results['ADB'] = {
                    'status': '❌',
                    'message': 'ADB no responde correctamente'
                }
        except FileNotFoundError:
            self.results['ADB'] = {
                'status': '❌',
                'message': 'ADB no encontrado en PATH'
            }
            
    def check_emulator(self):
        """Verificar emulador"""
        try:
            result = subprocess.run(['emulator', '-version'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                self.results['Emulator'] = {
                    'status': '✅',
                    'message': 'Emulador disponible'
                }
            else:
                self.results['Emulator'] = {
                    'status': '❌',
                    'message': 'Emulador no responde'
                }
        except FileNotFoundError:
            self.results['Emulator'] = {
                'status': '❌',
                'message': 'Emulador no encontrado en PATH'
            }
            
    def check_avds(self):
        """Verificar AVDs disponibles"""
        if self.android_home:
            try:
                avdmanager_path = Path(self.android_home) / "cmdline-tools" / "latest" / "bin" / "avdmanager"
                result = subprocess.run([str(avdmanager_path), 'list', 'avd'], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    avd_count = result.stdout.count('Name:')
                    self.results['AVDs'] = {
                        'status': '✅' if avd_count > 0 else '⚠️',
                        'message': f'{avd_count} AVDs encontrados'
                    }
                else:
                    self.results['AVDs'] = {
                        'status': '❌',
                        'message': 'Error listando AVDs'
                    }
            except Exception as e:
                self.results['AVDs'] = {
                    'status': '❌',
                    'message': f'Error verificando AVDs: {e}'
                }
                
    def check_devices(self):
        """Verificar dispositivos conectados"""
        try:
            result = subprocess.run(['adb', 'devices'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                devices = [line for line in lines if line.strip()]
                device_count = len(devices)
                
                self.results['Connected Devices'] = {
                    'status': '✅' if device_count > 0 else '⚠️',
                    'message': f'{device_count} dispositivos conectados',
                    'devices': devices
                }
            else:
                self.results['Connected Devices'] = {
                    'status': '❌',
                    'message': 'Error verificando dispositivos'
                }
        except Exception as e:
            self.results['Connected Devices'] = {
                'status': '❌',
                'message': f'Error: {e}'
            }
            
    def show_results(self):
        """Mostrar resultados de verificación"""
        print("\n" + "="*60)
        print("📊 RESULTADOS DE VERIFICACIÓN")
        print("="*60)
        
        for component, result in self.results.items():
            status = result['status']
            message = result['message']
            print(f"{status} {component}: {message}")
            
            if 'path' in result:
                print(f"   📁 Path: {result['path']}")
            if 'devices' in result and result['devices']:
                for device in result['devices']:
                    print(f"   📱 {device}")
                    
        print("\n💡 Recomendaciones:")
        
        # Verificar si todo está OK
        all_ok = all(r['status'] == '✅' for r in self.results.values())
        
        if all_ok:
            print("✅ Todo está configurado correctamente!")
            print("🚀 Listo para usar Appium con Android")
        else:
            warnings = [k for k, v in self.results.items() if v['status'] == '⚠️']
            errors = [k for k, v in self.results.items() if v['status'] == '❌']
            
            if errors:
                print(f"❌ Corregir errores en: {', '.join(errors)}")
            if warnings:
                print(f"⚠️ Revisar advertencias en: {', '.join(warnings)}")
                
    def generate_appium_capabilities(self):
        """Generar capabilities para Appium"""
        if self.android_home:
            try:
                # Obtener AVDs disponibles
                avdmanager_path = Path(self.android_home) / "cmdline-tools" / "latest" / "bin" / "avdmanager"
                result = subprocess.run([str(avdmanager_path), 'list', 'avd'], 
                                      capture_output=True, text=True)
                
                if result.returncode == 0:
                    # Parsear primera AVD disponible
                    lines = result.stdout.split('\n')
                    avd_name = None
                    
                    for line in lines:
                        if 'Name:' in line:
                            avd_name = line.split(':')[1].strip()
                            break
                            
                    if avd_name:
                        capabilities = {
                            "platformName": "Android",
                            "deviceName": avd_name,
                            "avd": avd_name,
                            "automationName": "UiAutomator2",
                            "newCommandTimeout": 300
                        }
                        
                        print("\n📋 Capabilities sugeridas para Appium:")
                        print(json.dumps(capabilities, indent=2))
                        
                        return capabilities
                        
            except Exception as e:
                print(f"Error generando capabilities: {e}")
                
        return None

# Función para crear configuración rápida
def quick_android_setup():
    """Setup rápido de Android para testing"""
    verifier = AndroidSetupVerifier()
    verifier.verify_installation()
    
    capabilities = verifier.generate_appium_capabilities()
    
    if capabilities:
        print("\n🎯 Para usar con Appium Python:")
        print(f"""
from appium import webdriver

desired_caps = {json.dumps(capabilities, indent=4)}

driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)
""")
```

### 🚀 Automatización de Setup

#### 1. Script de Instalación Automatizada

```bash
#!/bin/bash
# setup_android_automated.sh

set -e

echo "🚀 Instalación automatizada de Android Studio y SDK"

# Detectar OS
OS="$(uname -s)"
case "${OS}" in
    Linux*)     PLATFORM=linux;;
    Darwin*)    PLATFORM=mac;;
    CYGWIN*)    PLATFORM=windows;;
    MINGW*)     PLATFORM=windows;;
    *)          PLATFORM="unknown"
esac

echo "🖥️  Plataforma detectada: $PLATFORM"

# Configurar variables
ANDROID_HOME="$HOME/Android/Sdk"
ANDROID_STUDIO_VERSION="2023.1.1.28"

# Crear directorios
mkdir -p "$ANDROID_HOME"

# Descargar commandline tools
echo "📦 Descargando Android SDK command line tools..."

if [ "$PLATFORM" = "linux" ]; then
    TOOLS_URL="https://dl.google.com/android/repository/commandlinetools-linux-9477386_latest.zip"
elif [ "$PLATFORM" = "mac" ]; then
    TOOLS_URL="https://dl.google.com/android/repository/commandlinetools-mac-9477386_latest.zip"
else
    echo "❌ Plataforma no soportada para instalación automática"
    exit 1
fi

# Descargar y extraer
cd "$ANDROID_HOME"
curl -o commandlinetools.zip "$TOOLS_URL"
unzip commandlinetools.zip
mkdir -p cmdline-tools/latest
mv cmdline-tools/* cmdline-tools/latest/
rm commandlinetools.zip

# Configurar PATH temporal
export PATH="$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"

# Aceptar licencias
echo "📜 Aceptando licencias..."
yes | sdkmanager --licenses

# Instalar paquetes esenciales
echo "📦 Instalando paquetes SDK..."
sdkmanager "platforms;android-30"
sdkmanager "platforms;android-31" 
sdkmanager "platforms;android-32"
sdkmanager "build-tools;30.0.3"
sdkmanager "build-tools;31.0.0"
sdkmanager "platform-tools"
sdkmanager "emulator"
sdkmanager "system-images;android-30;google_apis;x86_64"
sdkmanager "system-images;android-31;google_apis;x86_64"

# Configurar variables de entorno
echo "🔧 Configurando variables de entorno..."

SHELL_RC=""
if [ -f "$HOME/.bashrc" ]; then
    SHELL_RC="$HOME/.bashrc"
elif [ -f "$HOME/.zshrc" ]; then
    SHELL_RC="$HOME/.zshrc"
fi

if [ -n "$SHELL_RC" ]; then
    echo "" >> "$SHELL_RC"
    echo "# Android SDK" >> "$SHELL_RC"
    echo "export ANDROID_HOME=\"$ANDROID_HOME\"" >> "$SHELL_RC"
    echo "export PATH=\"\$PATH:\$ANDROID_HOME/platform-tools:\$ANDROID_HOME/cmdline-tools/latest/bin:\$ANDROID_HOME/emulator\"" >> "$SHELL_RC"
    
    echo "✅ Variables agregadas a $SHELL_RC"
    echo "🔄 Ejecuta 'source $SHELL_RC' para aplicar cambios"
fi

# Crear AVD de prueba
echo "📱 Creando AVD de prueba..."
avdmanager create avd -n "TestDevice_API30" -k "system-images;android-30;google_apis;x86_64" -d "pixel_4" --force

echo "✅ Instalación completada!"
echo ""
echo "📋 Próximos pasos:"
echo "1. Ejecuta 'source $SHELL_RC' para cargar variables de entorno"
echo "2. Verifica con 'adb version'"
echo "3. Lista AVDs con 'avdmanager list avd'"
echo "4. Inicia emulador con 'emulator -avd TestDevice_API30'"
```

### 🛠️ Ejercicios Prácticos Avanzados

#### Ejercicio 1: Setup Completo Automatizado
1. Ejecutar script de verificación
2. Corregir problemas encontrados
3. Crear múltiples AVDs para testing
4. Probar conectividad con Appium

#### Ejercicio 2: Configuración Multi-Dispositivo
1. Configurar farm de dispositivos virtuales
2. Gestionar múltiples emuladores concurrentes
3. Balanceo de carga para tests paralelos

#### Ejercicio 3: Integración con CI/CD
1. Containerizar Android SDK
2. Configurar headless emulators
3. Integrar con GitLab CI

### 🚨 Troubleshooting Común

#### Problemas de Emulador
```bash
# Problema: Emulador no inicia
# Solución: Verificar aceleración hardware
emulator -accel-check

# Problema: AVD bootloop
# Solución: Wipe data y cold boot
emulator -avd TestDevice -wipe-data -no-snapshot-load

# Problema: Emulador lento
# Solución: Configurar aceleración GPU
emulator -avd TestDevice -gpu auto
```

#### Problemas de ADB
```bash
# Problema: device unauthorized  
# Solución: Reset ADB y reconectar
adb kill-server
adb start-server
adb devices

# Problema: Multiple devices
# Solución: Especificar device ID
adb -s DEVICE_ID shell
```

### 📚 Recursos Adicionales

- [Android Studio Download](https://developer.android.com/studio)
- [Android SDK Documentation](https://developer.android.com/studio/command-line)
- [AVD Manager Guide](https://developer.android.com/studio/run/managing-avds)
- [ADB Documentation](https://developer.android.com/studio/command-line/adb)

---

**Próximo**: [Proyectos Prácticos](../proyectos-practicos/)  
**Módulo Anterior**: [Módulo 7: Appium Mobile Testing](../07-appium-mobile-testing/)