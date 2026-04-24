# 🥒 Módulo 4: Behave - Behavior Driven Development ✅ COMPLETADO

> **Estado**: ✅ **MÓDULO COMPLETADO** - Testing BDD con data-driven implementado completamente.
> **Progreso del Curso**: 4/8 módulos principales | 🎯 Testing automatizado profesional

## 📖 Objetivos

- ✅ Entender los principios de BDD (Behavior Driven Development)
- ✅ Escribir pruebas en lenguaje natural con Gherkin
- ✅ Implementar step definitions en Python con Behave
- ✅ Crear suites completas de testing automatizado
- ✅ Implementar data-driven testing con múltiples fuentes

## 🎯 ¿Qué es BDD

**Behavior Driven Development** es una metodología que:

- 🗣️ Describe comportamientos en **lenguaje natural**
- 👥 Facilita **colaboración** entre técnicos y no-técnicos
- 📋 Usa **ejemplos concretos** para definir funcionalidades
- 🔄 Conecta **requisitos** con **código** de testing

## 🥒 Gherkin Language

Gherkin usa palabras clave para estructurar escenarios:

```gherkin
Feature: Login de usuario
  Como un usuario registrado
  Quiero poder iniciar sesión
  Para acceder a mi cuenta

  Background:
    Given que estoy en la página de login

  Scenario: Login exitoso
    Given que tengo credenciales válidas
    When ingreso mi email "user@test.com"
    And ingreso mi contraseña "password123"
    And hago clic en "Iniciar Sesión"
    Then debería ver mi dashboard
    And debería ver el mensaje "Bienvenido"

  Scenario Outline: Login fallido
    Given que estoy en la página de login
    When ingreso email "<email>"
    And ingreso contraseña "<password>"
    And hago clic en "Iniciar Sesión"
    Then debería ver el error "<mensaje_error>"

    Examples:
      | email           | password  | mensaje_error        |
      | user@test.com   | wrongpass | Contraseña incorrecta |
      | invalid@test.com| password123| Usuario no encontrado|
      |                 | password123| Email requerido      |
```

## 🐍 Behave con Python

### Estructura de Proyecto

```text
proyecto/
├── features/
│   ├── login.feature
│   ├── steps/
│   │   ├── __init__.py
│   │   ├── login_steps.py
│   │   └── common_steps.py
│   └── environment.py
├── src/
│   └── app.py
└── requirements.txt
```

### Step Definitions

```python
from behave import given, when, then
from selenium import webdriver

@given('que estoy en la página de login')
def step_estoy_en_login(context):
    context.driver.get("http://localhost:5000/login")

@when('ingreso mi email "{email}"')
def step_ingreso_email(context, email):
    element = context.driver.find_element("name", "email")
    element.send_keys(email)

@then('debería ver mi dashboard')
def step_veo_dashboard(context):
    assert "dashboard" in context.driver.current_url
```

## 🛠️ Configuración de Behave

### Instalación

✅ **Si ejecutaste `python scripts/setup_inicial.py`, Behave ya está instalado!**

**Para verificar tu configuración:**

```bash
# Verificar ambiente virtual activo
source venv/bin/activate  # Windows: venv\Scripts\activate

# Verificar que Behave está instalado
behave --version
selenium --version  # Para web testing
```

### Archivo environment.py

```python
from selenium import webdriver
import json
import os
from pathlib import Path

def before_all(context):
    """Se ejecuta antes de todos los escenarios"""
    context.config = load_config()
    context.test_data = load_test_data()

def before_scenario(context, scenario):
    """Se ejecuta antes de cada escenario"""
    if 'web' in scenario.tags:
        context.driver = webdriver.Chrome()
        context.driver.maximize_window()

def after_scenario(context, scenario):
    """Se ejecuta después de cada escenario"""
    if hasattr(context, 'driver'):
        context.driver.quit()

def load_config():
    """Carga configuración desde archivo JSON"""
    config_path = Path('features/config.json')
    if config_path.exists():
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

def load_test_data():
    """Carga datos de test desde archivo JSON"""
    data_path = Path('features/test_data.json')
    if data_path.exists():
        with open(data_path, 'r') as f:
            return json.load(f)
    return {}
```

## 📊 Data Driven Testing con Behave

**Data Driven Testing** permite ejecutar los mismos escenarios con diferentes conjuntos de datos, maximizando la cobertura de pruebas con mínimo código.

### 🎯 Scenario Outline - Tablas de Datos

```gherkin
Feature: Calculadora
  Como usuario
  Quiero realizar operaciones matemáticas
  Para obtener resultados precisos

  Scenario Outline: Operaciones básicas
    Given que tengo una calculadora
    When sumo "<numero1>" y "<numero2>"
    Then el resultado debería ser "<resultado>"

    Examples:
      | numero1 | numero2 | resultado |
      | 5       | 3       | 8         |
      | 10      | -2      | 8         |
      | 0       | 0       | 0         |
      | -5      | 5       | 0         |
      | 100     | 50      | 150       |

  Scenario Outline: División con validaciones
    Given que tengo una calculadora
    When divido "<dividendo>" entre "<divisor>"
    Then el resultado debería ser "<resultado>"
    And el estado debería ser "<estado>"

    Examples: Divisiones válidas
      | dividendo | divisor | resultado | estado |
      | 10        | 2       | 5.0       | ok     |
      | 15        | 3       | 5.0       | ok     |
      | 7         | 2       | 3.5       | ok     |

    Examples: Divisiones inválidas
      | dividendo | divisor | resultado | estado |
      | 10        | 0       | error     | error  |
      | -5        | 0       | error     | error  |
```

### 📋 Múltiples Examples en un Scenario

```gherkin
Feature: Validación de formularios

  Scenario Outline: Validar email
    Given que tengo un formulario de registro
    When ingreso el email "<email>"
    Then la validación debería ser "<valida>"
    And debería mostrar el mensaje "<mensaje>"

    Examples: Emails válidos
      | email              | valida | mensaje           |
      | user@test.com      | true   | Email válido      |
      | admin@company.org  | true   | Email válido      |
      | test.user@mail.co  | true   | Email válido      |

    Examples: Emails inválidos
      | email           | valida | mensaje                |
      | invalid-email   | false  | Formato inválido       |
      | @test.com       | false  | Falta nombre usuario   |
      | user@           | false  | Falta dominio          |
      |                 | false  | Email requerido        |
```

### 🗂️ Datos Externos - CSV y JSON

#### Usando archivos CSV

```gherkin
Feature: Procesamiento de usuarios

  Scenario: Cargar usuarios desde CSV
    Given que tengo el archivo "usuarios.csv"
    When proceso todos los usuarios
    Then debería crear "50" cuentas de usuario
    And todas deberían estar activas
```

```python
# steps/csv_steps.py
import csv
from behave import given, when, then

@given('que tengo el archivo "{archivo_csv}"')
def step_tengo_archivo_csv(context, archivo_csv):
    context.archivo_datos = f"features/data/{archivo_csv}"
    assert os.path.exists(context.archivo_datos)

@when('proceso todos los usuarios')
def step_proceso_usuarios(context):
    context.usuarios_procesados = []

    with open(context.archivo_datos, 'r') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            usuario = {
                'nombre': fila['nombre'],
                'email': fila['email'],
                'activo': True
            }
            context.usuarios_procesados.append(usuario)
            # Simular creación de usuario
            crear_usuario(usuario)

@then('debería crear "{cantidad}" cuentas de usuario')
def step_crear_cuentas(context, cantidad):
    assert len(context.usuarios_procesados) == int(cantidad)
```

#### Usando archivos JSON

```gherkin
Feature: API Testing con datos JSON

  Scenario: Crear productos desde JSON
    Given que tengo los datos de productos en "productos.json"
    When creo productos vía API
    Then todos los productos deberían estar en la base de datos
```

```python
# steps/json_steps.py
import json
import requests
from behave import given, when, then

@given('que tengo los datos de productos en "{archivo_json}"')
def step_datos_productos_json(context, archivo_json):
    ruta_archivo = f"features/data/{archivo_json}"
    with open(ruta_archivo, 'r') as f:
        context.productos_data = json.load(f)

@when('creo productos vía API')
def step_crear_productos_api(context):
    context.productos_creados = []

    for producto_data in context.productos_data['productos']:
        response = requests.post(
            f"{context.config['api_url']}/productos",
            json=producto_data,
            headers={'Authorization': f'Bearer {context.token}'}
        )

        assert response.status_code == 201
        context.productos_creados.append(response.json())

@then('todos los productos deberían estar en la base de datos')
def step_verificar_productos_db(context):
    for producto in context.productos_creados:
        # Verificar en base de datos
        response = requests.get(
            f"{context.config['api_url']}/productos/{producto['id']}"
        )
        assert response.status_code == 200
```

### 🎲 Datos Generados Dinámicamente

```python
# steps/dynamic_data_steps.py
from faker import Faker
import random
from behave import given, when, then

fake = Faker('es_ES')  # Datos en español

@given('que genero "{cantidad}" usuarios aleatorios')
def step_generar_usuarios_aleatorios(context, cantidad):
    context.usuarios_generados = []

    for _ in range(int(cantidad)):
        usuario = {
            'nombre': fake.name(),
            'email': fake.email(),
            'telefono': fake.phone_number(),
            'direccion': fake.address(),
            'edad': random.randint(18, 80),
            'activo': random.choice([True, False])
        }
        context.usuarios_generados.append(usuario)

@when('registro todos los usuarios generados')
def step_registrar_usuarios_generados(context):
    context.resultados_registro = []

    for usuario in context.usuarios_generados:
        resultado = registrar_usuario(usuario)
        context.resultados_registro.append(resultado)

@then('al menos el "{porcentaje}"% debería registrarse exitosamente')
def step_verificar_porcentaje_exito(context, porcentaje):
    exitosos = sum(1 for r in context.resultados_registro if r['exito'])
    total = len(context.resultados_registro)
    porcentaje_exito = (exitosos / total) * 100

    assert porcentaje_exito >= float(porcentaje)
```

### 🔄 Parametrización Avanzada

```gherkin
Feature: Testing de API con múltiples configuraciones

  Scenario Outline: Autenticación en diferentes ambientes
    Given que estoy conectado al ambiente "<ambiente>"
    When me autentico con usuario "<usuario>" y password "<password>"
    Then debería recibir token válido
    And el token debería expirar en "<expiracion>" minutos

    Examples: Ambiente desarrollo
      | ambiente | usuario     | password  | expiracion |
      | dev      | dev_user    | dev123    | 60         |
      | dev      | test_user   | test123   | 30         |

    Examples: Ambiente staging
      | ambiente | usuario     | password  | expiracion |
      | staging  | stage_user  | stage123  | 120        |
      | staging  | qa_user     | qa123     | 90         |

    Examples: Ambiente producción
      | ambiente | usuario     | password  | expiracion |
      | prod     | prod_user   | prod123   | 240        |
```

### 📈 Data Providers con Python

```python
# features/data_providers.py
def get_user_test_data():
    """Proveedor de datos de usuarios para testing"""
    return [
        {
            'categoria': 'admin',
            'usuarios': [
                {'username': 'admin1', 'role': 'super_admin'},
                {'username': 'admin2', 'role': 'admin'},
            ]
        },
        {
            'categoria': 'regular',
            'usuarios': [
                {'username': 'user1', 'role': 'user'},
                {'username': 'user2', 'role': 'viewer'},
            ]
        }
    ]

def get_api_endpoints():
    """Endpoints de API para testing"""
    return [
        {'method': 'GET', 'url': '/api/users', 'auth_required': True},
        {'method': 'POST', 'url': '/api/users', 'auth_required': True},
        {'method': 'PUT', 'url': '/api/users/{id}', 'auth_required': True},
        {'method': 'DELETE', 'url': '/api/users/{id}', 'auth_required': True},
        {'method': 'GET', 'url': '/api/public', 'auth_required': False},
    ]

# steps/data_provider_steps.py
from features.data_providers import get_user_test_data, get_api_endpoints

@given('que tengo datos de usuarios para testing')
def step_datos_usuarios_testing(context):
    context.user_data = get_user_test_data()

@when('pruebo todos los tipos de usuario')
def step_probar_tipos_usuario(context):
    context.resultados_prueba = []

    for categoria_data in context.user_data:
        for usuario in categoria_data['usuarios']:
            resultado = probar_usuario(usuario)
            context.resultados_prueba.append({
                'usuario': usuario,
                'categoria': categoria_data['categoria'],
                'resultado': resultado
            })
```

### 🗄️ Integración con Base de Datos

```python
# steps/database_steps.py
import sqlite3
import json
from behave import given, when, then

@given('que tengo una base de datos con datos de prueba')
def step_base_datos_prueba(context):
    # Crear base de datos temporal
    context.db_connection = sqlite3.connect(':memory:')
    context.cursor = context.db_connection.cursor()

    # Crear tablas
    context.cursor.execute('''
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            activo BOOLEAN DEFAULT 1
        )
    ''')

    # Insertar datos de prueba desde JSON
    with open('features/data/usuarios_seed.json', 'r') as f:
        seed_data = json.load(f)

    for usuario in seed_data['usuarios']:
        context.cursor.execute(
            'INSERT INTO usuarios (nombre, email, activo) VALUES (?, ?, ?)',
            (usuario['nombre'], usuario['email'], usuario['activo'])
        )

    context.db_connection.commit()

@when('busco usuarios con filtro "{filtro}"')
def step_buscar_usuarios_filtro(context, filtro):
    if filtro == 'activos':
        query = 'SELECT * FROM usuarios WHERE activo = 1'
    elif filtro == 'inactivos':
        query = 'SELECT * FROM usuarios WHERE activo = 0'
    else:
        query = f'SELECT * FROM usuarios WHERE nombre LIKE "%{filtro}%"'

    context.cursor.execute(query)
    context.usuarios_encontrados = context.cursor.fetchall()
```

### 🧪 Testing con Datos Sensibles

```python
# features/secure_data_handler.py
import os
import base64
from cryptography.fernet import Fernet

class SecureDataHandler:
    def __init__(self):
        key = os.environ.get('TEST_ENCRYPTION_KEY', Fernet.generate_key())
        self.fernet = Fernet(key)

    def encrypt_test_data(self, data):
        """Encripta datos sensibles para testing"""
        json_data = json.dumps(data)
        encrypted = self.fernet.encrypt(json_data.encode())
        return base64.b64encode(encrypted).decode()

    def decrypt_test_data(self, encrypted_data):
        """Desencripta datos para uso en tests"""
        encrypted_bytes = base64.b64decode(encrypted_data.encode())
        decrypted = self.fernet.decrypt(encrypted_bytes)
        return json.loads(decrypted.decode())

# steps/secure_steps.py
@given('que tengo credenciales encriptadas')
def step_credenciales_encriptadas(context):
    handler = SecureDataHandler()

    # Cargar credenciales encriptadas
    with open('features/data/credenciales.enc', 'r') as f:
        encrypted_creds = f.read()

    context.credenciales = handler.decrypt_test_data(encrypted_creds)
```

## 🎯 Mejores Prácticas para Data Driven Testing

### ✅ Organización de Datos

```text
features/
├── data/
│   ├── usuarios/
│   │   ├── usuarios_validos.json
│   │   ├── usuarios_invalidos.csv
│   │   └── usuarios_edge_cases.json
│   ├── api/
│   │   ├── endpoints.json
│   │   └── payloads.json
│   └── config/
│       ├── dev.json
│       ├── staging.json
│       └── prod.json
├── steps/
│   ├── data_helpers.py
│   └── validators.py
└── environment.py
```

### 🔧 Helper Functions

```python
# steps/data_helpers.py
import json
import csv
from pathlib import Path
from typing import List, Dict, Any

class DataHelper:
    @staticmethod
    def load_json_data(filename: str) -> Dict[str, Any]:
        """Carga datos desde archivo JSON"""
        path = Path(f"features/data/{filename}")
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    @staticmethod
    def load_csv_data(filename: str) -> List[Dict[str, str]]:
        """Carga datos desde archivo CSV"""
        path = Path(f"features/data/{filename}")
        with open(path, 'r', encoding='utf-8') as f:
            return list(csv.DictReader(f))

    @staticmethod
    def filter_data(data: List[Dict], filter_key: str, filter_value: str):
        """Filtra datos basado en criterios"""
        return [item for item in data if item.get(filter_key) == filter_value]

    @staticmethod
    def validate_data_structure(data: Dict, required_fields: List[str]) -> bool:
        """Valida que los datos tengan la estructura requerida"""
        return all(field in data for field in required_fields)
```

### 📊 Reporting Avanzado

```python
# features/data_reporter.py
class DataDrivenReporter:
    def __init__(self):
        self.test_results = []
        self.data_coverage = {}

    def record_test_result(self, scenario_name: str, data_set: Dict,
                          result: str, execution_time: float):
        """Registra resultado de test con datos específicos"""
        self.test_results.append({
            'scenario': scenario_name,
            'data_set': data_set,
            'result': result,
            'execution_time': execution_time,
            'timestamp': datetime.now()
        })

    def calculate_data_coverage(self):
        """Calcula cobertura de datos de testing"""
        for result in self.test_results:
            scenario = result['scenario']
            if scenario not in self.data_coverage:
                self.data_coverage[scenario] = {
                    'total_data_sets': 0,
                    'passed_data_sets': 0,
                    'failed_data_sets': 0
                }

            self.data_coverage[scenario]['total_data_sets'] += 1

            if result['result'] == 'passed':
                self.data_coverage[scenario]['passed_data_sets'] += 1
            else:
                self.data_coverage[scenario]['failed_data_sets'] += 1

    def generate_report(self) -> str:
        """Genera reporte de cobertura de datos"""
        self.calculate_data_coverage()

        report = "\n📊 DATA DRIVEN TESTING REPORT\n"
        report += "=" * 50 + "\n"

        for scenario, coverage in self.data_coverage.items():
            total = coverage['total_data_sets']
            passed = coverage['passed_data_sets']
            failed = coverage['failed_data_sets']
            pass_rate = (passed / total) * 100 if total > 0 else 0

            report += f"\n📋 {scenario}\n"
            report += f"   Total data sets: {total}\n"
            report += f"   ✅ Passed: {passed}\n"
            report += f"   ❌ Failed: {failed}\n"
            report += f"   📈 Pass rate: {pass_rate:.1f}%\n"

        return report
```

## 🚀 Ejemplo Completo: E-commerce Testing

### Feature con Data Driven Testing

```gherkin
Feature: Sistema de E-commerce
  Como desarrollador
  Quiero probar el sistema de e-commerce con diferentes datos
  Para asegurar que funciona en todos los escenarios

  Background:
    Given que tengo acceso al sistema de e-commerce
    And la base de datos está limpia

  Scenario Outline: Registro de usuarios
    Given que estoy en la página de registro
    When completo el formulario con:
      | campo     | valor      |
      | nombre    | <nombre>   |
      | email     | <email>    |
      | password  | <password> |
    And hago clic en "Registrar"
    Then debería ver el mensaje "<mensaje>"
    And el estatus debería ser "<estatus>"

    Examples: Registros válidos
      | nombre    | email           | password  | mensaje              | estatus |
      | Juan Pérez| juan@email.com  | Pass123!  | Registro exitoso     | success |
      | Ana López | ana@test.org    | SecureP@ss| Bienvenida Ana       | success |

    Examples: Registros inválidos
      | nombre    | email           | password  | mensaje              | estatus |
      |           | juan@email.com  | Pass123!  | Nombre requerido     | error   |
      | Juan      | email-invalido  | Pass123!  | Email inválido       | error   |
      | Juan      | juan@email.com  | 123       | Password muy simple  | error   |

  Scenario: Procesamiento de órdenes desde CSV
    Given que tengo el archivo "ordenes_prueba.csv" con 100 órdenes
    When proceso todas las órdenes en batch
    Then el 95% de las órdenes deberían procesarse exitosamente
    And deberían generarse las facturas correspondientes
    And el inventario debería actualizarse correctamente
```

def before_all(context):
    """Setup inicial"""
    context.config.setup_logging()

def before_scenario(context, scenario):
    """Setup antes de cada escenario"""
    context.driver = webdriver.Chrome()
    context.base_url = "http://localhost:5000"

def after_scenario(context, scenario):
    """Cleanup después de cada escenario"""
    if hasattr(context, 'driver'):
        context.driver.quit()

```text

## 📋 Comandos Útiles

```bash
# Ejecutar todas las features
behave

# Ejecutar una feature específica
behave features/login.feature

# Ejecutar con tags
behave --tags=@smoke

# Generar reporte HTML
behave -f html -o reports/

# Modo dry-run (solo parseo)
behave --dry-run

# Mostrar pasos no implementados
behave --show-undefined-steps
```

## 🎯 Ejercicios Prácticos

### 1. **Web Testing**: Testing de aplicación web con Selenium

### 2. **API Testing**: Testing de REST API

### 3. **Database Testing**: Validación de datos

### 4. **Mobile Testing**: Preparación para Appium

## 🏷️ Tags y Organización

```gherkin
@smoke @login
Feature: Login funcional

@regression @security  
Scenario: Prevenir ataques de fuerza bruta

@wip  # Work In Progress
Scenario: Nueva funcionalidad en desarrollo
```

Ejecutar por tags:

```bash
behave --tags=smoke           # Solo pruebas smoke
behave --tags=regression      # Solo regression
behave --tags="smoke or api"  # Smoke O API
behave --tags="smoke and not wip"  # Smoke pero NO wip
```

## 🎨 Reportes y Integración

### Formatos de Reporte

- **HTML**: Reportes visuales
- **JSON**: Para integración con CI/CD
- **JUnit XML**: Para Jenkins/GitLab CI

### Integración CI/CD

```yaml
# .gitlab-ci.yml
test:
  script:
    - pip install -r requirements.txt
    - behave -f json -o test_results.json
  artifacts:
    reports:
      junit: test_results.xml
```

## ⚠️ Buenas Prácticas

### ✅ DO

- Escribe escenarios **legibles** para no-técnicos
- Usa **Background** para setup común
- Organiza steps en **archivos separados** por funcionalidad
- Usa **tags** para organizar ejecución
- Implementa **Page Object Model** para UI testing

### ❌ DON'T

- No escribas escenarios **demasiado técnicos**
- No uses **muchos pasos** en un escenario
- No **dupliques** step definitions
- No hagas **assertions complejas** en steps

## ⏱️ Tiempo Estimado: 1-2 semanas

---

**Archivo siguiente**: `../05-git-basico/README.md`

## 💡 Soluciones de referencia

Cuando hayas intentado resolver los ejercicios por tu cuenta (¡o te hayas
implementación de referencia con notas de diseño, errores comunes y
enlaces para profundizar.

> ⚠️ Evita leerlas antes de intentar. El aprendizaje real está en el proceso
> de equivocarse, no en copiar la respuesta correcta.
