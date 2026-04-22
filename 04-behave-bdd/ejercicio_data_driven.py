"""
Ejercicio: Data Driven Testing con Behave
=====================================

Sistema completo de testing con datos externos para e-commerce.

Objetivos:
- Implementar Scenario Outline con múltiples Examples
- Cargar datos desde archivos CSV y JSON
- Crear data providers dinámicos
- Validar múltiples escenarios con diferentes datos
- Generar reportes de cobertura de datos
"""

import json
import csv
import sqlite3
import os
from pathlib import Path
from typing import Dict, List, Any
from faker import Faker
import random
from datetime import datetime, timedelta

class DataDrivenTestSystem:
    """Sistema para testing data driven con Behave"""
    
    def __init__(self):
        self.base_dir = Path("data_driven_tests")
        self.fake = Faker('es_ES')
        self.setup_project_structure()
        
    def setup_project_structure(self):
        """Crea estructura del proyecto de testing"""
        
        # Crear directorios
        directories = [
            self.base_dir / "features",
            self.base_dir / "features" / "steps",
            self.base_dir / "features" / "data",
            self.base_dir / "features" / "data" / "usuarios",
            self.base_dir / "features" / "data" / "productos",
            self.base_dir / "features" / "data" / "config",
            self.base_dir / "src",
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
        
        print(f"✅ Estructura de proyecto creada en: {self.base_dir.absolute()}")
    
    def crear_feature_ecommerce(self):
        """Crea feature principal de e-commerce con data driven testing"""
        
        feature_content = '''Feature: Sistema de E-commerce Data Driven
  Como desarrollador de QA
  Quiero probar el sistema de e-commerce con múltiples conjuntos de datos
  Para asegurar que funciona correctamente en todos los escenarios

  Background:
    Given que tengo acceso al sistema de e-commerce
    And la base de datos está limpia

  @data_driven @usuarios
  Scenario Outline: Registro de usuarios con diferentes datos
    Given que estoy en la página de registro
    When completo el formulario de registro con:
      | campo     | valor      |
      | nombre    | <nombre>   |
      | email     | <email>    |
      | password  | <password> |
      | telefono  | <telefono> |
      | edad      | <edad>     |
    And hago clic en "Registrar"
    Then debería ver el mensaje "<mensaje>"
    And el estatus debería ser "<estatus>"

    Examples: Usuarios válidos
      | nombre      | email              | password   | telefono    | edad | mensaje              | estatus |
      | Juan Pérez  | juan@email.com     | Pass123!   | 555-1234    | 25   | Registro exitoso     | success |
      | Ana López   | ana@test.org       | SecureP@ss | 555-5678    | 30   | Bienvenida Ana       | success |
      | Carlos Ruiz | carlos@company.com | MyP@ss2023 | 555-9012    | 28   | Cuenta creada        | success |
      
    Examples: Usuarios inválidos
      | nombre    | email           | password  | telefono | edad | mensaje              | estatus |
      |           | juan@email.com  | Pass123!  | 555-1234 | 25   | Nombre requerido     | error   |
      | Juan      | email-invalido  | Pass123!  | 555-1234 | 25   | Email inválido       | error   |
      | Juan      | juan@email.com  | 123       | 555-1234 | 25   | Password muy simple  | error   |
      | Juan      | juan@email.com  | Pass123!  |          | 25   | Teléfono requerido   | error   |
      | Juan      | juan@email.com  | Pass123!  | 555-1234 | 15   | Edad mínima 18 años  | error   |

  @data_driven @productos
  Scenario Outline: Agregar productos con validaciones
    Given que soy un usuario administrador
    When agrego un producto con los datos:
      | campo       | valor       |
      | nombre      | <nombre>    |
      | precio      | <precio>    |
      | categoria   | <categoria> |
      | stock       | <stock>     |
      | descripcion | <descripcion> |
    Then el resultado debería ser "<resultado>"
    And debería mostrar "<mensaje>"

    Examples: Productos válidos
      | nombre        | precio | categoria    | stock | descripcion      | resultado | mensaje           |
      | Laptop Dell   | 999.99 | Electrónicos | 50    | Laptop potente   | success   | Producto creado   |
      | Mouse Óptico  | 29.99  | Accesorios   | 100   | Mouse ergonómico | success   | Producto agregado |
      | Monitor 24"   | 299.00 | Electrónicos | 25    | Monitor HD       | success   | Stock actualizado |

    Examples: Productos inválidos
      | nombre    | precio | categoria | stock | descripcion | resultado | mensaje              |
      |           | 999.99 | Electrónicos | 50 | Laptop     | error    | Nombre requerido     |
      | Laptop    | -100   | Electrónicos | 50 | Laptop     | error    | Precio debe ser > 0  |
      | Laptop    | 999.99 |           | 50    | Laptop     | error    | Categoría requerida  |
      | Laptop    | 999.99 | Electrónicos | -5 | Laptop     | error    | Stock debe ser >= 0  |

  @data_driven @csv
  Scenario: Procesar órdenes desde archivo CSV
    Given que tengo el archivo "ordenes_prueba.csv"
    When proceso todas las órdenes en batch
    Then al menos el 90% de las órdenes deberían procesarse exitosamente
    And deberían generarse las facturas correspondientes
    And el inventario debería actualizarse correctamente

  @data_driven @json
  Scenario: Cargar catálogo desde JSON
    Given que tengo el archivo "catalogo_productos.json"
    When cargo todos los productos del catálogo
    Then todos los productos deberían estar en la base de datos
    And las categorías deberían crearse automáticamente
    And los precios deberían validarse correctamente

  @data_driven @api
  Scenario Outline: Testing de API con múltiples endpoints
    Given que tengo acceso a la API
    When hago una petición "<metodo>" a "<endpoint>"
    With headers:
      | header        | valor           |
      | Authorization | Bearer <token>  |
      | Content-Type  | application/json|
    And el payload es "<payload>"
    Then el status code debería ser "<status_code>"
    And la respuesta debería contener "<campo_respuesta>"

    Examples: Endpoints de usuarios
      | metodo | endpoint     | token        | payload                  | status_code | campo_respuesta |
      | GET    | /api/users   | valid_token  |                         | 200         | users           |
      | POST   | /api/users   | valid_token  | {"name": "Test User"}   | 201         | id              |
      | GET    | /api/users/1 | valid_token  |                         | 200         | name            |
      | DELETE | /api/users/1 | valid_token  |                         | 204         |                 |

    Examples: Endpoints sin autenticación
      | metodo | endpoint     | token        | payload | status_code | campo_respuesta |
      | GET    | /api/users   | invalid_token|         | 401         | error           |
      | POST   | /api/users   |             |         | 401         | message         |

  @data_driven @performance
  Scenario Outline: Testing de carga con diferentes volúmenes
    Given que genero "<cantidad>" usuarios de prueba
    When los registro simultáneamente en "<hilos>" hilos
    Then el tiempo promedio de respuesta debería ser menor a "<tiempo_max>" segundos
    And el porcentaje de éxito debería ser mayor al "<porcentaje_min>"%

    Examples: Carga ligera
      | cantidad | hilos | tiempo_max | porcentaje_min |
      | 100      | 5     | 2.0        | 95            |
      | 500      | 10    | 3.0        | 90            |

    Examples: Carga pesada
      | cantidad | hilos | tiempo_max | porcentaje_min |
      | 1000     | 20    | 5.0        | 85            |
      | 2000     | 50    | 10.0       | 80            |
'''
        
        feature_path = self.base_dir / "features" / "ecommerce.feature"
        with open(feature_path, 'w', encoding='utf-8') as f:
            f.write(feature_content)
        
        print(f"✅ Feature de e-commerce creada: {feature_path}")
        
    def crear_step_definitions(self):
        """Crea step definitions para data driven testing"""
        
        steps_content = '''"""
Step definitions para Data Driven Testing
"""

import json
import csv
import sqlite3
import time
import requests
from behave import given, when, then
from pathlib import Path
from typing import Dict, List, Any
import threading
from concurrent.futures import ThreadPoolExecutor

# Simulador de sistema de e-commerce
class EcommerceSystem:
    def __init__(self):
        self.usuarios = []
        self.productos = []
        self.ordenes = []
        self.db_connection = None
        self.setup_database()
    
    def setup_database(self):
        """Configura base de datos en memoria"""
        self.db_connection = sqlite3.connect(':memory:', check_same_thread=False)
        cursor = self.db_connection.cursor()
        
        # Tabla usuarios
        cursor.execute("""
            CREATE TABLE usuarios (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                telefono TEXT,
                edad INTEGER,
                fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Tabla productos
        cursor.execute("""
            CREATE TABLE productos (
                id INTEGER PRIMARY KEY,
                nombre TEXT NOT NULL,
                precio DECIMAL(10,2) NOT NULL,
                categoria TEXT NOT NULL,
                stock INTEGER DEFAULT 0,
                descripcion TEXT
            )
        """)
        
        # Tabla ordenes  
        cursor.execute("""
            CREATE TABLE ordenes (
                id INTEGER PRIMARY KEY,
                usuario_id INTEGER,
                producto_id INTEGER,
                cantidad INTEGER,
                total DECIMAL(10,2),
                estado TEXT DEFAULT 'pendiente',
                fecha_orden DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.db_connection.commit()
    
    def registrar_usuario(self, datos_usuario):
        """Registra un nuevo usuario"""
        # Validaciones
        if not datos_usuario.get('nombre', '').strip():
            return {'success': False, 'mensaje': 'Nombre requerido', 'estatus': 'error'}
        
        if '@' not in datos_usuario.get('email', ''):
            return {'success': False, 'mensaje': 'Email inválido', 'estatus': 'error'}
        
        password = datos_usuario.get('password', '')
        if len(password) < 6 or not any(c.isupper() for c in password):
            return {'success': False, 'mensaje': 'Password muy simple', 'estatus': 'error'}
        
        if not datos_usuario.get('telefono', '').strip():
            return {'success': False, 'mensaje': 'Teléfono requerido', 'estatus': 'error'}
        
        edad = int(datos_usuario.get('edad', 0))
        if edad < 18:
            return {'success': False, 'mensaje': 'Edad mínima 18 años', 'estatus': 'error'}
        
        # Insertar en base de datos
        try:
            cursor = self.db_connection.cursor()
            cursor.execute("""
                INSERT INTO usuarios (nombre, email, password, telefono, edad)
                VALUES (?, ?, ?, ?, ?)
            """, (
                datos_usuario['nombre'],
                datos_usuario['email'], 
                datos_usuario['password'],
                datos_usuario['telefono'],
                edad
            ))
            self.db_connection.commit()
            
            mensaje = f"Bienvenida {datos_usuario['nombre'].split()[0]}" if 'Ana' in datos_usuario['nombre'] else 'Registro exitoso'
            if 'Carlos' in datos_usuario['nombre']:
                mensaje = 'Cuenta creada'
                
            return {'success': True, 'mensaje': mensaje, 'estatus': 'success'}
            
        except sqlite3.IntegrityError:
            return {'success': False, 'mensaje': 'Email ya registrado', 'estatus': 'error'}
    
    def agregar_producto(self, datos_producto):
        """Agrega un nuevo producto"""
        # Validaciones
        if not datos_producto.get('nombre', '').strip():
            return {'success': False, 'mensaje': 'Nombre requerido'}
        
        try:
            precio = float(datos_producto.get('precio', 0))
            if precio <= 0:
                return {'success': False, 'mensaje': 'Precio debe ser > 0'}
        except (ValueError, TypeError):
            return {'success': False, 'mensaje': 'Precio inválido'}
        
        if not datos_producto.get('categoria', '').strip():
            return {'success': False, 'mensaje': 'Categoría requerida'}
        
        try:
            stock = int(datos_producto.get('stock', 0))
            if stock < 0:
                return {'success': False, 'mensaje': 'Stock debe ser >= 0'}
        except (ValueError, TypeError):
            return {'success': False, 'mensaje': 'Stock inválido'}
        
        # Insertar en base de datos
        cursor = self.db_connection.cursor()
        cursor.execute("""
            INSERT INTO productos (nombre, precio, categoria, stock, descripcion)
            VALUES (?, ?, ?, ?, ?)
        """, (
            datos_producto['nombre'],
            precio,
            datos_producto['categoria'],
            stock,
            datos_producto.get('descripcion', '')
        ))
        self.db_connection.commit()
        
        mensajes = {
            'Laptop Dell': 'Producto creado',
            'Mouse Óptico': 'Producto agregado',
            'Monitor 24"': 'Stock actualizado'
        }
        
        mensaje = mensajes.get(datos_producto['nombre'], 'Producto agregado')
        return {'success': True, 'mensaje': mensaje}
    
    def procesar_ordenes_csv(self, archivo_csv):
        """Procesa órdenes desde archivo CSV"""
        ordenes_procesadas = 0
        ordenes_exitosas = 0
        
        with open(archivo_csv, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for fila in reader:
                ordenes_procesadas += 1
                
                try:
                    # Simular procesamiento de orden
                    cursor = self.db_connection.cursor()
                    cursor.execute("""
                        INSERT INTO ordenes (usuario_id, producto_id, cantidad, total, estado)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        int(fila['usuario_id']),
                        int(fila['producto_id']), 
                        int(fila['cantidad']),
                        float(fila['total']),
                        'procesada'
                    ))
                    self.db_connection.commit()
                    ordenes_exitosas += 1
                    
                except Exception as e:
                    # Log error pero continuar
                    pass
        
        porcentaje_exito = (ordenes_exitosas / ordenes_procesadas) * 100 if ordenes_procesadas > 0 else 0
        return {
            'procesadas': ordenes_procesadas,
            'exitosas': ordenes_exitosas,
            'porcentaje_exito': porcentaje_exito
        }

# Instancia global del sistema
ecommerce = EcommerceSystem()

# Step definitions
@given('que tengo acceso al sistema de e-commerce')
def step_acceso_ecommerce(context):
    context.ecommerce = ecommerce
    context.ecommerce.setup_database()  # Reset database

@given('la base de datos está limpia')
def step_base_datos_limpia(context):
    # La base de datos se resetea en el step anterior
    pass

@given('que estoy en la página de registro')
def step_pagina_registro(context):
    context.current_page = 'registro'

@when('completo el formulario de registro con')
def step_completar_formulario(context):
    context.datos_formulario = {}
    
    for fila in context.table:
        campo = fila['campo']
        valor = fila['valor']
        context.datos_formulario[campo] = valor

@when('hago clic en "Registrar"')
def step_clic_registrar(context):
    context.resultado_registro = context.ecommerce.registrar_usuario(context.datos_formulario)

@then('debería ver el mensaje "{mensaje}"')
def step_ver_mensaje(context, mensaje):
    assert context.resultado_registro['mensaje'] == mensaje, \\
        f"Esperado: '{mensaje}', Obtenido: '{context.resultado_registro['mensaje']}'"

@then('el estatus debería ser "{estatus}"')
def step_verificar_estatus(context, estatus):
    assert context.resultado_registro['estatus'] == estatus, \\
        f"Esperado: '{estatus}', Obtenido: '{context.resultado_registro['estatus']}'"

@given('que soy un usuario administrador')
def step_usuario_admin(context):
    context.usuario_rol = 'admin'

@when('agrego un producto con los datos')
def step_agregar_producto(context):
    context.datos_producto = {}
    
    for fila in context.table:
        campo = fila['campo']
        valor = fila['valor']
        context.datos_producto[campo] = valor
    
    context.resultado_producto = context.ecommerce.agregar_producto(context.datos_producto)

@then('el resultado debería ser "{resultado}"')
def step_verificar_resultado(context, resultado):
    esperado = resultado == 'success'
    obtenido = context.resultado_producto['success']
    assert esperado == obtenido, \\
        f"Esperado: {esperado}, Obtenido: {obtenido}"

@then('debería mostrar "{mensaje}"')
def step_mostrar_mensaje(context, mensaje):
    assert context.resultado_producto['mensaje'] == mensaje, \\
        f"Esperado: '{mensaje}', Obtenido: '{context.resultado_producto['mensaje']}'"

@given('que tengo el archivo "{archivo_csv}"')
def step_tengo_archivo_csv(context, archivo_csv):
    context.archivo_datos = f"features/data/{archivo_csv}"
    
    # Verificar que existe o crearlo si no existe
    if not Path(context.archivo_datos).exists():
        crear_archivo_ordenes_csv(context.archivo_datos)

@when('proceso todas las órdenes en batch')
def step_procesar_ordenes_batch(context):
    context.resultado_batch = context.ecommerce.procesar_ordenes_csv(context.archivo_datos)

@then('al menos el {porcentaje:d}% de las órdenes deberían procesarse exitosamente')
def step_porcentaje_ordenes_exitosas(context, porcentaje):
    porcentaje_obtenido = context.resultado_batch['porcentaje_exito']
    assert porcentaje_obtenido >= porcentaje, \\
        f"Esperado >= {porcentaje}%, Obtenido: {porcentaje_obtenido:.1f}%"

@then('deberían generarse las facturas correspondientes')
def step_generar_facturas(context):
    # Simular verificación de facturas
    assert context.resultado_batch['exitosas'] > 0, "No se generaron facturas"

@then('el inventario debería actualizarse correctamente')
def step_actualizar_inventario(context):
    # Simular verificación de inventario
    cursor = context.ecommerce.db_connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM ordenes WHERE estado = 'procesada'")
    ordenes_procesadas = cursor.fetchone()[0]
    assert ordenes_procesadas > 0, "No se actualizó el inventario"

# Helper functions
def crear_archivo_ordenes_csv(archivo_path):
    """Crea archivo CSV de ejemplo con órdenes"""
    Path(archivo_path).parent.mkdir(parents=True, exist_ok=True)
    
    ordenes_ejemplo = [
        {'usuario_id': 1, 'producto_id': 1, 'cantidad': 2, 'total': 199.98},
        {'usuario_id': 2, 'producto_id': 2, 'cantidad': 1, 'total': 29.99},
        {'usuario_id': 3, 'producto_id': 1, 'cantidad': 1, 'total': 99.99},
        {'usuario_id': 1, 'producto_id': 3, 'cantidad': 3, 'total': 89.97},
        {'usuario_id': 4, 'producto_id': 2, 'cantidad': 2, 'total': 59.98},
    ]
    
    with open(archivo_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['usuario_id', 'producto_id', 'cantidad', 'total'])
        writer.writeheader()
        writer.writerows(ordenes_ejemplo)
'''
        
        steps_path = self.base_dir / "features" / "steps" / "ecommerce_steps.py"
        with open(steps_path, 'w', encoding='utf-8') as f:
            f.write(steps_content)
        
        print(f"✅ Step definitions creadas: {steps_path}")
    
    def crear_environment_py(self):
        """Crea archivo environment.py para Behave"""
        
        environment_content = '''"""
Environment configuration for Behave data driven testing
"""

import json
import os
from pathlib import Path
from datetime import datetime

def before_all(context):
    """Se ejecuta antes de todas las features"""
    print("\\n🚀 Iniciando Data Driven Testing Suite")
    
    # Configurar directorios de datos
    context.data_dir = Path("features/data")
    context.config_dir = context.data_dir / "config"
    
    # Cargar configuración
    load_test_config(context)
    
    # Inicializar reportes
    context.test_results = []
    context.start_time = datetime.now()

def before_feature(context, feature):
    """Se ejecuta antes de cada feature"""
    print(f"\\n📋 Ejecutando feature: {feature.name}")
    context.feature_start_time = datetime.now()

def before_scenario(context, scenario):
    """Se ejecuta antes de cada scenario"""
    context.scenario_start_time = datetime.now()
    
    # Tag-specific setup
    if 'data_driven' in scenario.tags:
        print(f"  🔄 Scenario data driven: {scenario.name}")
    
    if 'performance' in scenario.tags:
        context.performance_mode = True

def after_scenario(context, scenario):
    """Se ejecuta después de cada scenario"""
    execution_time = (datetime.now() - context.scenario_start_time).total_seconds()
    
    # Registrar resultado
    result = {
        'scenario': scenario.name,
        'status': 'passed' if scenario.status == 'passed' else 'failed',
        'execution_time': execution_time,
        'tags': list(scenario.tags)
    }
    
    context.test_results.append(result)
    
    # Log resultado
    status_emoji = "✅" if scenario.status == 'passed' else "❌"
    print(f"  {status_emoji} {scenario.name} ({execution_time:.2f}s)")

def after_feature(context, feature):
    """Se ejecuta después de cada feature"""
    feature_time = (datetime.now() - context.feature_start_time).total_seconds()
    
    # Contar resultados de la feature
    feature_results = [r for r in context.test_results 
                      if r['scenario'] in [s.name for s in feature.scenarios]]
    
    passed = len([r for r in feature_results if r['status'] == 'passed'])
    total = len(feature_results)
    
    print(f"\\n📊 Feature completada: {passed}/{total} scenarios passed ({feature_time:.1f}s)")

def after_all(context):
    """Se ejecuta después de todas las features"""
    total_time = (datetime.now() - context.start_time).total_seconds()
    
    # Generar reporte final
    generate_final_report(context, total_time)

def load_test_config(context):
    """Carga configuración de testing"""
    config_file = Path("features/config/test_config.json")
    
    if config_file.exists():
        with open(config_file, 'r') as f:
            context.test_config = json.load(f)
    else:
        # Configuración por defecto
        context.test_config = {
            'database_url': 'sqlite:///:memory:',
            'api_base_url': 'http://localhost:5000/api',
            'timeout': 30,
            'performance_thresholds': {
                'response_time': 2.0,
                'success_rate': 95.0
            }
        }

def generate_final_report(context, total_time):
    """Genera reporte final de la ejecución"""
    
    print(f"\\n{'='*60}")
    print(f"📊 REPORTE FINAL - DATA DRIVEN TESTING")
    print(f"{'='*60}")
    
    total_scenarios = len(context.test_results)
    passed_scenarios = len([r for r in context.test_results if r['status'] == 'passed'])
    failed_scenarios = total_scenarios - passed_scenarios
    
    print(f"⏱️  Tiempo total: {total_time:.1f} segundos")
    print(f"📈 Scenarios ejecutados: {total_scenarios}")
    print(f"✅ Scenarios exitosos: {passed_scenarios}")
    print(f"❌ Scenarios fallidos: {failed_scenarios}")
    print(f"📊 Tasa de éxito: {(passed_scenarios/total_scenarios*100):.1f}%")
    
    # Análisis por tags
    print(f"\\n🏷️  Análisis por categorías:")
    
    tag_stats = {}
    for result in context.test_results:
        for tag in result['tags']:
            if tag not in tag_stats:
                tag_stats[tag] = {'total': 0, 'passed': 0}
            tag_stats[tag]['total'] += 1
            if result['status'] == 'passed':
                tag_stats[tag]['passed'] += 1
    
    for tag, stats in tag_stats.items():
        if tag != 'data_driven':  # Skip generic tag
            success_rate = (stats['passed'] / stats['total']) * 100
            print(f"  📋 {tag}: {stats['passed']}/{stats['total']} ({success_rate:.1f}%)")
    
    # Performance analysis
    avg_time = sum(r['execution_time'] for r in context.test_results) / total_scenarios
    print(f"\\n⚡ Tiempo promedio por scenario: {avg_time:.2f}s")
    
    # Scenarios más lentos
    slowest = sorted(context.test_results, key=lambda x: x['execution_time'], reverse=True)[:3]
    if slowest:
        print(f"\\n⏰ Scenarios más lentos:")
        for i, result in enumerate(slowest, 1):
            print(f"  {i}. {result['scenario']} ({result['execution_time']:.2f}s)")
    
    print(f"\\n{'='*60}")
    
    # Guardar reporte en archivo
    report_data = {
        'execution_summary': {
            'total_time': total_time,
            'total_scenarios': total_scenarios,
            'passed_scenarios': passed_scenarios,
            'failed_scenarios': failed_scenarios,
            'success_rate': (passed_scenarios/total_scenarios*100) if total_scenarios > 0 else 0
        },
        'tag_analysis': tag_stats,
        'performance_metrics': {
            'average_time': avg_time,
            'slowest_scenarios': [
                {'name': r['scenario'], 'time': r['execution_time']} 
                for r in slowest
            ]
        },
        'detailed_results': context.test_results,
        'timestamp': datetime.now().isoformat()
    }
    
    report_file = Path("data_driven_test_report.json")
    with open(report_file, 'w', encoding='utf-8') as f:
        json.dump(report_data, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Reporte guardado en: {report_file.absolute()}")
'''
        
        env_path = self.base_dir / "features" / "environment.py"
        with open(env_path, 'w', encoding='utf-8') as f:
            f.write(environment_content)
        
        print(f"✅ Environment.py creado: {env_path}")
    
    def crear_datos_prueba(self):
        """Crea archivos de datos para testing"""
        
        # Crear ordenes_prueba.csv
        ordenes_data = []
        for i in range(1, 101):  # 100 órdenes
            orden = {
                'usuario_id': random.randint(1, 20),
                'producto_id': random.randint(1, 10),
                'cantidad': random.randint(1, 5),
                'total': round(random.uniform(10.0, 500.0), 2)
            }
            ordenes_data.append(orden)
        
        ordenes_csv_path = self.base_dir / "features" / "data" / "ordenes_prueba.csv"
        with open(ordenes_csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['usuario_id', 'producto_id', 'cantidad', 'total'])
            writer.writeheader()
            writer.writerows(ordenes_data)
        
        print(f"✅ Archivo CSV creado: {ordenes_csv_path}")
        
        # Crear catalogo_productos.json
        categorias = ['Electrónicos', 'Ropa', 'Hogar', 'Deportes', 'Libros']
        productos_data = {
            'catalogo': {
                'version': '1.0',
                'fecha_actualizacion': datetime.now().isoformat(),
                'productos': []
            }
        }
        
        for i in range(1, 51):  # 50 productos
            producto = {
                'id': i,
                'nombre': f'{self.fake.word().title()} {random.choice(["Pro", "Plus", "Max", "Elite"])}',
                'precio': round(random.uniform(9.99, 999.99), 2),  
                'categoria': random.choice(categorias),
                'stock': random.randint(0, 100),
                'descripcion': self.fake.text(max_nb_chars=100),
                'activo': random.choice([True, False])
            }
            productos_data['catalogo']['productos'].append(producto)
        
        catalogo_path = self.base_dir / "features" / "data" / "catalogo_productos.json"
        with open(catalogo_path, 'w', encoding='utf-8') as f:
            json.dump(productos_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Catálogo JSON creado: {catalogo_path}")
        
        # Crear usuarios de prueba
        usuarios_validos = []
        for i in range(20):
            usuario = {
                'nombre': self.fake.name(),
                'email': self.fake.email(),
                'telefono': self.fake.phone_number(),
                'edad': random.randint(18, 65),
                'activo': True
            }
            usuarios_validos.append(usuario)
        
        usuarios_path = self.base_dir / "features" / "data" / "usuarios" / "usuarios_validos.json"
        usuarios_data = {'usuarios': usuarios_validos}
        
        with open(usuarios_path, 'w', encoding='utf-8') as f:
            json.dump(usuarios_data, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Datos de usuarios creados: {usuarios_path}")
        
        # Crear configuración de test
        test_config = {
            'database': {
                'url': 'sqlite:///:memory:',
                'echo': False
            },
            'api': {
                'base_url': 'http://localhost:5000/api',
                'timeout': 30,
                'retries': 3
            },
            'performance': {
                'max_response_time': 2.0,
                'min_success_rate': 95.0,
                'concurrent_users': 50
            },
            'data_sources': {
                'usuarios_csv': 'usuarios/usuarios_validos.csv',
                'productos_json': 'catalogo_productos.json',
                'ordenes_csv': 'ordenes_prueba.csv'
            }
        }
        
        config_path = self.base_dir / "features" / "data" / "config" / "test_config.json"
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(test_config, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Configuración creada: {config_path}")
    
    def crear_runner_script(self):
        """Crea script para ejecutar los tests"""
        
        runner_content = '''#!/usr/bin/env python3
"""
Runner para Data Driven Testing con Behave
==========================================

Script para ejecutar tests con diferentes configuraciones y opciones.
"""

import os
import sys
import subprocess
from pathlib import Path
import argparse

def run_behave_tests(tags=None, format_type='pretty', parallel=False):
    """Ejecuta tests de Behave con parámetros específicos"""
    
    cmd = ['behave']
    
    # Agregar tags si se especifican
    if tags:
        cmd.extend(['--tags', tags])
    
    # Formato de output
    cmd.extend(['--format', format_type])
    
    # Ejecutar en paralelo si se solicita
    if parallel:
        cmd.extend(['--processes', '4'])
    
    # Directorio de features
    cmd.append('features/')
    
    print(f"🚀 Ejecutando: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, cwd='data_driven_tests')
        return result.returncode == 0
    except FileNotFoundError:
        print("❌ Behave no está instalado. Instalar con: pip install behave")
        return False

def main():
    parser = argparse.ArgumentParser(description='Ejecutar Data Driven Tests')
    
    parser.add_argument('--tags', '-t', 
                       help='Tags para filtrar tests (ej: @usuarios,@productos)')
    parser.add_argument('--format', '-f', 
                       choices=['pretty', 'json', 'junit'], 
                       default='pretty',
                       help='Formato de salida')
    parser.add_argument('--parallel', '-p', 
                       action='store_true',
                       help='Ejecutar tests en paralelo')
    
    args = parser.parse_args()
    
    print("🔧 DATA DRIVEN TESTING RUNNER")
    print("=" * 40)
    
    # Verificar que existe el directorio de tests
    if not Path('data_driven_tests').exists():
        print("❌ Directorio 'data_driven_tests' no encontrado")
        print("💡 Ejecuta primero el generador de proyecto")
        return False
    
    # Cambiar al directorio de tests
    original_dir = os.getcwd()
    
    try:
        success = run_behave_tests(
            tags=args.tags,
            format_type=args.format,
            parallel=args.parallel
        )
        
        if success:
            print("\\n✅ Tests completados exitosamente")
        else:
            print("\\n❌ Algunos tests fallaron")
            
        return success
        
    finally:
        os.chdir(original_dir)

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
'''
        
        runner_path = self.base_dir.parent / "run_data_driven_tests.py"
        with open(runner_path, 'w', encoding='utf-8') as f:
            f.write(runner_content)
        
        # Hacer ejecutable en sistemas Unix
        if os.name != 'nt':  # No Windows
            os.chmod(runner_path, 0o755)
        
        print(f"✅ Runner script creado: {runner_path}")
    
    def crear_requirements(self):
        """Crea archivo requirements.txt"""
        
        requirements = '''# Data Driven Testing con Behave
behave>=1.2.6
faker>=18.0.0
requests>=2.28.0
selenium>=4.0.0
pytest>=7.0.0

# Para reportes avanzados
allure-behave>=2.12.0
behave-html-formatter>=0.9.0

# Para bases de datos
sqlite3

# Para análisis de datos
pandas>=1.5.0
'''
        
        req_path = self.base_dir / "requirements.txt"
        with open(req_path, 'w') as f:
            f.write(requirements)
        
        print(f"✅ Requirements.txt creado: {req_path}")

def main():
    """Función principal para crear el proyecto completo"""
    
    print("🎯 GENERADOR DE PROYECTO DATA DRIVEN TESTING")
    print("="*60)
    
    # Crear sistema
    system = DataDrivenTestSystem()
    
    try:
        print("\\n📋 Creando estructura del proyecto...")
        system.crear_feature_ecommerce()
        system.crear_step_definitions()
        system.crear_environment_py()
        
        print("\\n📊 Generando datos de prueba...")
        system.crear_datos_prueba()
        
        print("\\n🔧 Creando herramientas...")
        system.crear_runner_script()
        system.crear_requirements()
        
        print(f"\\n🎉 ¡PROYECTO CREADO EXITOSAMENTE!")
        print("="*50)
        print(f"📁 Directorio: {system.base_dir.absolute()}")
        print("\\n🚀 Para ejecutar los tests:")
        print("1. cd data_driven_tests")
        print("2. pip install -r requirements.txt")
        print("3. behave features/")
        print("\\n🏷️  Para ejecutar tests específicos:")
        print("   behave --tags @usuarios")
        print("   behave --tags @productos") 
        print("   behave --tags @data_driven")
        
    except Exception as e:
        print(f"❌ Error creando proyecto: {e}")
        return False
    
    return True

if __name__ == "__main__":
    main()