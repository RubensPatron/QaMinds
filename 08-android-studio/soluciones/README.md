# Soluciones del Módulo 08: Android Studio

📄 **Verificador ejecutable del entorno**:
[`verificar_android_solucion.sh`](verificar_android_solucion.sh) — checa
variables de entorno, PATH, SDK components y device conectado.

## 🎯 Checklist de instalación

- [ ] Android Studio instalado (Koala o superior)
- [ ] SDK Platform 34+ descargado (SDK Manager)
- [ ] SDK Platform-Tools instalado (adb, fastboot)
- [ ] Emulador x86_64 creado (AVD Manager)
- [ ] Variables de entorno:

  ```bash
  # Linux/macOS (~/.bashrc | ~/.zshrc)
  export ANDROID_HOME=$HOME/Android/Sdk
  export PATH=$PATH:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator
  ```

  ```powershell
  # Windows (PowerShell, permanente)
  [Environment]::SetEnvironmentVariable("ANDROID_HOME",
      "$env:LOCALAPPDATA\Android\Sdk", "User")
  ```

- [ ] `adb version` y `emulator -list-avds` responden

## 📱 AVD desde CLI (sin UI)

```bash
# Listar system images disponibles
sdkmanager --list | grep system-images

# Instalar uno
sdkmanager "system-images;android-34;google_apis;x86_64"

# Crear AVD
avdmanager create avd \
    -n Pixel_API_34 \
    -k "system-images;android-34;google_apis;x86_64" \
    -d pixel_6

# Arrancar
emulator -avd Pixel_API_34 -no-snapshot-load
```

## 🔌 `adb` — comandos esenciales

```bash
adb devices                           # lista dispositivos
adb kill-server && adb start-server   # resetea daemon

adb install app.apk                   # instala
adb install -r app.apk                # reinstala manteniendo datos
adb uninstall com.ejemplo.app

adb shell                             # shell del dispositivo
adb shell pm list packages            # paquetes instalados
adb shell am start -n com.ejemplo/.MainActivity

adb logcat                            # logs en vivo
adb logcat *:E                        # solo errores
adb logcat --pid=$(adb shell pidof -s com.ejemplo)

adb push local.txt /sdcard/           # subir archivo
adb pull /sdcard/out.png ./           # bajar archivo
adb shell screencap -p /sdcard/s.png  # screenshot

adb shell input text "hola"           # simula teclado
adb shell input keyevent 4            # back
adb shell input tap 500 1000          # tap en coordenadas
```

## 🔍 Inspeccionar UI

- **Layout Inspector** (Android Studio): en vivo sobre app debug
- **UI Automator Viewer** (`$ANDROID_HOME/tools/bin/uiautomatorviewer`,
  legacy pero útil)
- **Appium Inspector**: alternativa externa, funciona con
  `uiautomator2`

## 🏗️ Estructura del proyecto Android

```text
MiApp/
├── app/
│   ├── build.gradle.kts
│   └── src/
│       ├── main/
│       │   ├── AndroidManifest.xml
│       │   ├── java/com/ejemplo/app/
│       │   │   └── MainActivity.kt
│       │   └── res/
│       │       ├── layout/activity_main.xml
│       │       └── values/strings.xml
│       ├── androidTest/              # tests instrumentados (device)
│       └── test/                     # unit tests (JVM)
├── build.gradle.kts
└── settings.gradle.kts
```

## 🧪 Espresso vs Appium

| Criterio                 | Espresso                  | Appium                     |
| ------------------------ | ------------------------- | -------------------------- |
| Velocidad                | Muy rápido (in-process)   | Lento (IPC via HTTP)       |
| Multi-plataforma         | Solo Android              | Android + iOS + web        |
| Lenguaje del test        | Kotlin/Java (mismo proyecto) | Python/Java/JS/cualquiera |
| Flujos cross-app         | Limitado                  | Nativo                     |
| Instalación              | Incluido en proyecto      | Server aparte + drivers    |

**Regla**: si tienes acceso al código fuente de la app y solo es
Android, prefiere **Espresso**. Para QA externo o multi-plataforma,
**Appium**.

## 🐛 Errores comunes

1. **`INSTALL_FAILED_INSUFFICIENT_STORAGE`** → AVD con poca RAM/disco.
   En AVD Manager: _Show Advanced Settings_ → SD Card 1GB+.
2. **Emulador lentísimo** → instala HAXM (Intel) o habilita Hyper-V
   (Windows). Usa image **x86_64**, no ARM.
3. **`adb` no detecta dispositivo** → Windows: instala driver del
   fabricante. Linux: agrega regla udev. En el dispositivo:
   Settings → Developer Options → USB debugging ON.
4. **Gradle lento en cada build** → habilita offline mode tras el
   primer sync, y aumenta `org.gradle.jvmargs=-Xmx4g` en
   `gradle.properties`.

## 📚 Para profundizar

- <https://developer.android.com/studio/command-line>
- <https://developer.android.com/training/testing/espresso>
- `scrcpy` — mirror del dispositivo a tu PC sin Android Studio
