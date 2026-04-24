# 🔧 Módulo 2: Ambientes Virtuales ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Configuraciones y ejercicios verificados funcionalmente.
> **Progreso del Curso**: 2/8 módulos principales | 🎯 Preparación para desarrollo profesional

## 📖 Objetivos

- ✅ Entender qué son los ambientes virtuales y por qué son importantes
- ✅ Crear y gestionar ambientes virtuales con diferentes herramientas
- ✅ Manejar dependencias de proyectos de forma aislada
- ✅ Configurar ambientes para diferentes proyectos

## ❓ ¿Por qué Ambientes Virtuales

Los ambientes virtuales permiten:

- 🚫 **Evitar conflictos** entre versiones de paquetes
- 🔒 **Aislar dependencias** por proyecto
- 🌍 **Compartir configuraciones** reproducibles
- 🧹 **Mantener limpio** el sistema principal

## 🛠️ Herramientas Cubiertas

### 2.1 venv (Recomendado para principiantes)

- Incluido con Python 3.3+
- Ligero y simple
- Ideal para proyectos básicos

### 2.2 virtualenv

- Más potente que venv
- Compatible con Python 2 y 3
- Más opciones de configuración

### 2.3 conda

- Gestor de paquetes y ambientes
- Ideal para ciencia de datos
- Maneja dependencias no-Python

### 2.4 pipenv

- Combina pip y virtualenv
- Usa archivos Pipfile
- Gestión moderna de dependencias

### 2.5 poetry

- Gestión avanzada de dependencias
- Construcción y publicación de paquetes
- Resolución inteligente de conflictos

## 📋 Comandos Esenciales

### Con venv

```bash
# Crear ambiente
python -m venv nombre_ambiente

# Activar (Windows)
nombre_ambiente\\Scripts\\activate

# Activar (Linux/Mac)
source nombre_ambiente/bin/activate

# Desactivar
deactivate

# Instalar paquetes
pip install paquete

# Guardar dependencias
pip freeze > requirements.txt

# Instalar desde requirements
pip install -r requirements.txt
```

### Con conda

```bash
# Crear ambiente
conda create -n nombre_ambiente python=3.12

# Activar
conda activate nombre_ambiente

# Instalar paquetes
conda install paquete

# Lista ambientes
conda env list

# Exportar ambiente
conda env export > environment.yml

# Crear desde archivo
conda env create -f environment.yml
```

## 🎯 Ejercicios Prácticos

1. **Proyecto Web**: Ambiente para aplicación Flask
2. **Proyecto Data Science**: Ambiente con pandas, numpy, matplotlib
3. **Proyecto Testing**: Ambiente con pytest, behave
4. **Comparativa**: Mismo proyecto con diferentes herramientas

## 📁 Estructura Recomendada

```text
mi-proyecto/
│
├── venv/                 # Ambiente virtual (no subir a git)
├── src/                  # Código fuente
├── tests/                # Pruebas
├── docs/                 # Documentación
├── requirements.txt      # Dependencias
├── .gitignore           # Archivos a ignorar
└── README.md            # Documentación del proyecto
```

### ⚠️ Buenas Prácticas

✅ **Si ejecutaste `python scripts/setup_inicial.py`, tu ambiente virtual está listo!**

**Para verificar tu configuración en este módulo:**

```bash
# 🆕 Script de verificación automática
python init_module.py

# O verificar manualmente:
python -c "import sys; print('✅ Ambiente virtual activo' if sys.prefix != sys.base_prefix else '❌ Activar ambiente virtual')"
```

- ✅ **Siempre** usa ambientes virtuales
- ✅ **Include** requirements.txt en tu proyecto
- ✅ **Nombra** los ambientes de forma descriptiva
- ❌ **No subas** la carpeta del ambiente virtual a git
- ❌ **No instales** paquetes globalmente para proyectos específicos

## 🔧 Configuración de IDEs

### VS Code

1. Instalar extensión Python
2. Seleccionar intérprete del ambiente virtual
3. Configurar terminal integrado

### PyCharm

1. Project Interpreter → Add → Virtual Environment  
2. Seleccionar ambiente existente o crear nuevo

## ⏱️ Tiempo Estimado: 3-5 días

---

**Archivo siguiente**: `../03-pip-y-paquetes/README.md`

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
