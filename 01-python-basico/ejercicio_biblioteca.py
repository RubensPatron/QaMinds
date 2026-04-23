"""
Ejercicio 4: Sistema de Biblioteca
=================================

Sistema completo de gestión de biblioteca con libros, usuarios y préstamos.

Objetivos:
- Programación orientada a objetos avanzada
- Múltiples clases con relaciones
- Manejo de fechas y tiempo
- Persistencia de datos complejos
- Sistema de validaciones
- Reportes estadísticos
"""

import datetime
import json
import uuid
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional, Union


class EstadoLibro(Enum):
    """Estados posibles de un libro"""

    DISPONIBLE = "disponible"
    PRESTADO = "prestado"
    RESERVADO = "reservado"
    EN_REPARACION = "en_reparacion"
    PERDIDO = "perdido"


class TipoUsuario(Enum):
    """Tipos de usuario de la biblioteca"""

    ESTUDIANTE = "estudiante"
    PROFESOR = "profesor"
    MIEMBRO_GENERAL = "miembro_general"
    ADMINISTRADOR = "administrador"


@dataclass
class ConfiguracionPrestamo:
    """Configuración de préstamos por tipo de usuario"""

    dias_prestamo: int
    max_libros_simultaneos: int
    puede_renovar: bool
    multa_por_dia: float


class Libro:
    """Clase que representa un libro en la biblioteca"""

    def __init__(
        self,
        isbn: str,
        titulo: str,
        autor: str,
        editorial: str = "",
        año_publicacion: int = None,
        genero: str = "",
        num_paginas: int = 0,
    ):
        self.isbn = self._validar_isbn(isbn)
        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.editorial = editorial.strip()
        self.año_publicacion = año_publicacion
        self.genero = genero.strip()
        self.num_paginas = num_paginas
        self.estado = EstadoLibro.DISPONIBLE
        self.fecha_adquisicion = datetime.date.today()
        self.veces_prestado = 0
        self.calificacion_promedio = 0.0
        self.calificaciones = []

    def _validar_isbn(self, isbn: str) -> str:
        """Valida formato básico de ISBN"""
        isbn_limpio = isbn.replace("-", "").replace(" ", "")

        if not isbn_limpio.isdigit():
            raise ValueError("ISBN debe contener solo números")

        if len(isbn_limpio) not in [10, 13]:
            raise ValueError("ISBN debe tener 10 o 13 dígitos")

        return isbn_limpio

    def esta_disponible(self) -> bool:
        """Verifica si el libro está disponible para préstamo"""
        return self.estado == EstadoLibro.DISPONIBLE

    def prestar(self):
        """Marca el libro como prestado"""
        if not self.esta_disponible():
            raise ValueError(f"Libro no disponible. Estado actual: {self.estado.value}")

        self.estado = EstadoLibro.PRESTADO
        self.veces_prestado += 1

    def devolver(self):
        """Marca el libro como devuelto"""
        if self.estado != EstadoLibro.PRESTADO:
            raise ValueError(
                f"Libro no está prestado. Estado actual: {self.estado.value}"
            )

        self.estado = EstadoLibro.DISPONIBLE

    def agregar_calificacion(self, calificacion: int):
        """Agrega una calificación al libro (1-5)"""
        if not 1 <= calificacion <= 5:
            raise ValueError("Calificación debe estar entre 1 y 5")

        self.calificaciones.append(calificacion)
        self.calificacion_promedio = sum(self.calificaciones) / len(self.calificaciones)

    def __str__(self) -> str:
        estado_emoji = {
            EstadoLibro.DISPONIBLE: "✅",
            EstadoLibro.PRESTADO: "📖",
            EstadoLibro.RESERVADO: "📋",
            EstadoLibro.EN_REPARACION: "🔧",
            EstadoLibro.PERDIDO: "❌",
        }

        return f"{estado_emoji[self.estado]} '{self.titulo}' por {self.autor} (ISBN: {self.isbn})"

    def to_dict(self) -> Dict:
        """Convierte el libro a diccionario para serialización"""
        return {
            "isbn": self.isbn,
            "titulo": self.titulo,
            "autor": self.autor,
            "editorial": self.editorial,
            "año_publicacion": self.año_publicacion,
            "genero": self.genero,
            "num_paginas": self.num_paginas,
            "estado": self.estado.value,
            "fecha_adquisicion": self.fecha_adquisicion.isoformat(),
            "veces_prestado": self.veces_prestado,
            "calificacion_promedio": self.calificacion_promedio,
            "calificaciones": self.calificaciones,
        }

    @classmethod
    def from_dict(cls, datos: Dict) -> "Libro":
        """Crea un libro desde un diccionario"""
        libro = cls(
            isbn=datos["isbn"],
            titulo=datos["titulo"],
            autor=datos["autor"],
            editorial=datos.get("editorial", ""),
            año_publicacion=datos.get("año_publicacion"),
            genero=datos.get("genero", ""),
            num_paginas=datos.get("num_paginas", 0),
        )

        libro.estado = EstadoLibro(datos["estado"])
        libro.fecha_adquisicion = datetime.date.fromisoformat(
            datos["fecha_adquisicion"]
        )
        libro.veces_prestado = datos.get("veces_prestado", 0)
        libro.calificacion_promedio = datos.get("calificacion_promedio", 0.0)
        libro.calificaciones = datos.get("calificaciones", [])

        return libro


class Usuario:
    """Clase que representa un usuario de la biblioteca"""

    def __init__(
        self,
        id_usuario: str,
        nombre: str,
        email: str,
        tipo_usuario: TipoUsuario,
        telefono: str = "",
    ):
        self.id_usuario = id_usuario
        self.nombre = nombre.strip()
        self.email = self._validar_email(email)
        self.tipo_usuario = tipo_usuario
        self.telefono = telefono.strip()
        self.fecha_registro = datetime.date.today()
        self.activo = True
        self.multas_pendientes = 0.0
        self.historial_prestamos = []

    def _validar_email(self, email: str) -> str:
        """Validación básica de email"""
        email = email.strip().lower()
        if "@" not in email or "." not in email.split("@")[1]:
            raise ValueError("Email inválido")
        return email

    def puede_solicitar_prestamo(
        self, configuracion: ConfiguracionPrestamo, prestamos_actuales: int
    ) -> tuple[bool, str]:
        """Verifica si el usuario puede solicitar un préstamo"""
        if not self.activo:
            return False, "Usuario inactivo"

        if self.multas_pendientes > 0:
            return False, f"Multas pendientes: ${self.multas_pendientes:.2f}"

        if prestamos_actuales >= configuracion.max_libros_simultaneos:
            return (
                False,
                f"Máximo de {configuracion.max_libros_simultaneos} libros simultáneos alcanzado",
            )

        return True, "Usuario habilitado para préstamo"

    def agregar_multa(self, monto: float):
        """Agrega una multa al usuario"""
        self.multas_pendientes += monto

    def pagar_multa(self, monto: float) -> float:
        """Paga una multa parcial o total"""
        if monto > self.multas_pendientes:
            monto = self.multas_pendientes

        self.multas_pendientes -= monto
        return monto

    def __str__(self) -> str:
        estado = "🟢" if self.activo else "🔴"
        multa_info = (
            f" (Multa: ${self.multas_pendientes:.2f})"
            if self.multas_pendientes > 0
            else ""
        )
        return f"{estado} {self.nombre} ({self.tipo_usuario.value}){multa_info}"

    def to_dict(self) -> Dict:
        """Convierte el usuario a diccionario"""
        return {
            "id_usuario": self.id_usuario,
            "nombre": self.nombre,
            "email": self.email,
            "tipo_usuario": self.tipo_usuario.value,
            "telefono": self.telefono,
            "fecha_registro": self.fecha_registro.isoformat(),
            "activo": self.activo,
            "multas_pendientes": self.multas_pendientes,
            "historial_prestamos": self.historial_prestamos,
        }

    @classmethod
    def from_dict(cls, datos: Dict) -> "Usuario":
        """Crea un usuario desde diccionario"""
        usuario = cls(
            id_usuario=datos["id_usuario"],
            nombre=datos["nombre"],
            email=datos["email"],
            tipo_usuario=TipoUsuario(datos["tipo_usuario"]),
            telefono=datos.get("telefono", ""),
        )

        usuario.fecha_registro = datetime.date.fromisoformat(datos["fecha_registro"])
        usuario.activo = datos["activo"]
        usuario.multas_pendientes = datos["multas_pendientes"]
        usuario.historial_prestamos = datos.get("historial_prestamos", [])

        return usuario


class Prestamo:
    """Clase que representa un préstamo de libro"""

    def __init__(self, isbn_libro: str, id_usuario: str, dias_prestamo: int):
        self.id_prestamo = str(uuid.uuid4())[:8]
        self.isbn_libro = isbn_libro
        self.id_usuario = id_usuario
        self.fecha_prestamo = datetime.date.today()
        self.fecha_vencimiento = self.fecha_prestamo + datetime.timedelta(
            days=dias_prestamo
        )
        self.fecha_devolucion = None
        self.renovaciones = 0
        self.max_renovaciones = 2
        self.multa_generada = 0.0

    def esta_vencido(self) -> bool:
        """Verifica si el préstamo está vencido"""
        if self.fecha_devolucion:
            return False  # Ya fue devuelto
        return datetime.date.today() > self.fecha_vencimiento

    def dias_retraso(self) -> int:
        """Calcula los días de retraso"""
        if not self.esta_vencido():
            return 0

        fecha_referencia = self.fecha_devolucion or datetime.date.today()
        return (fecha_referencia - self.fecha_vencimiento).days

    def calcular_multa(self, multa_por_dia: float) -> float:
        """Calcula la multa por retraso"""
        dias_retraso = self.dias_retraso()
        return dias_retraso * multa_por_dia if dias_retraso > 0 else 0.0

    def renovar(self, dias_adicionales: int) -> bool:
        """Renueva el préstamo si es posible"""
        if self.renovaciones >= self.max_renovaciones:
            return False

        if self.esta_vencido():
            return False

        self.fecha_vencimiento += datetime.timedelta(days=dias_adicionales)
        self.renovaciones += 1
        return True

    def devolver(self):
        """Marca el préstamo como devuelto"""
        self.fecha_devolucion = datetime.date.today()

    def __str__(self) -> str:
        estado = "📚" if not self.fecha_devolucion else "✅"
        vencimiento = (
            "⚠️ VENCIDO" if self.esta_vencido() else f"Vence: {self.fecha_vencimiento}"
        )
        return f"{estado} [{self.id_prestamo}] {vencimiento}"

    def to_dict(self) -> Dict:
        """Convierte el préstamo a diccionario"""
        return {
            "id_prestamo": self.id_prestamo,
            "isbn_libro": self.isbn_libro,
            "id_usuario": self.id_usuario,
            "fecha_prestamo": self.fecha_prestamo.isoformat(),
            "fecha_vencimiento": self.fecha_vencimiento.isoformat(),
            "fecha_devolucion": (
                self.fecha_devolucion.isoformat() if self.fecha_devolucion else None
            ),
            "renovaciones": self.renovaciones,
            "max_renovaciones": self.max_renovaciones,
            "multa_generada": self.multa_generada,
        }

    @classmethod
    def from_dict(cls, datos: Dict) -> "Prestamo":
        """Crea un préstamo desde diccionario"""
        # Calcular días de préstamo desde las fechas
        fecha_prestamo = datetime.date.fromisoformat(datos["fecha_prestamo"])
        fecha_vencimiento = datetime.date.fromisoformat(datos["fecha_vencimiento"])
        dias_prestamo = (fecha_vencimiento - fecha_prestamo).days

        prestamo = cls(
            isbn_libro=datos["isbn_libro"],
            id_usuario=datos["id_usuario"],
            dias_prestamo=dias_prestamo,
        )

        # Restaurar datos
        prestamo.id_prestamo = datos["id_prestamo"]
        prestamo.fecha_prestamo = fecha_prestamo
        prestamo.fecha_vencimiento = fecha_vencimiento
        prestamo.renovaciones = datos.get("renovaciones", 0)
        prestamo.max_renovaciones = datos.get("max_renovaciones", 2)
        prestamo.multa_generada = datos.get("multa_generada", 0.0)

        if datos["fecha_devolucion"]:
            prestamo.fecha_devolucion = datetime.date.fromisoformat(
                datos["fecha_devolucion"]
            )

        return prestamo


class SistemaBiblioteca:
    """Sistema principal de gestión de biblioteca"""

    CONFIGURACIONES_PRESTAMO = {
        TipoUsuario.ESTUDIANTE: ConfiguracionPrestamo(14, 3, True, 0.50),
        TipoUsuario.PROFESOR: ConfiguracionPrestamo(30, 5, True, 1.00),
        TipoUsuario.MIEMBRO_GENERAL: ConfiguracionPrestamo(7, 2, False, 0.25),
        TipoUsuario.ADMINISTRADOR: ConfiguracionPrestamo(365, 10, True, 0.00),
    }

    def __init__(self, archivo_datos: str = "biblioteca.json"):
        self.archivo_datos = archivo_datos
        self.libros: Dict[str, Libro] = {}  # ISBN -> Libro
        self.usuarios: Dict[str, Usuario] = {}  # ID -> Usuario
        self.prestamos: Dict[str, Prestamo] = {}  # ID_prestamo -> Prestamo
        self.cargar_datos()

    def agregar_libro(self, libro: Libro) -> bool:
        """Agrega un libro al sistema"""
        if libro.isbn in self.libros:
            print(f"⚠️ Libro con ISBN {libro.isbn} ya existe")
            return False

        self.libros[libro.isbn] = libro
        self.guardar_datos()
        print(f"📚 Libro '{libro.titulo}' agregado correctamente")
        return True

    def agregar_usuario(self, usuario: Usuario) -> bool:
        """Agrega un usuario al sistema"""
        if usuario.id_usuario in self.usuarios:
            print(f"⚠️ Usuario con ID {usuario.id_usuario} ya existe")
            return False

        self.usuarios[usuario.id_usuario] = usuario
        self.guardar_datos()
        print(f"👤 Usuario '{usuario.nombre}' registrado correctamente")
        return True

    def buscar_libros(self, termino: str, campo: str = "titulo") -> List[Libro]:
        """Busca libros por diferentes campos"""
        termino = termino.lower()
        libros_encontrados = []

        for libro in self.libros.values():
            valor_campo = ""

            if campo == "titulo":
                valor_campo = libro.titulo.lower()
            elif campo == "autor":
                valor_campo = libro.autor.lower()
            elif campo == "isbn":
                valor_campo = libro.isbn
            elif campo == "genero":
                valor_campo = libro.genero.lower()

            if termino in valor_campo:
                libros_encontrados.append(libro)

        return libros_encontrados

    def prestar_libro(self, isbn: str, id_usuario: str) -> tuple[bool, str]:
        """Procesa un préstamo de libro"""
        # Validar libro
        if isbn not in self.libros:
            return False, "Libro no encontrado"

        libro = self.libros[isbn]
        if not libro.esta_disponible():
            return False, f"Libro no disponible. Estado: {libro.estado.value}"

        # Validar usuario
        if id_usuario not in self.usuarios:
            return False, "Usuario no encontrado"

        usuario = self.usuarios[id_usuario]
        configuracion = self.CONFIGURACIONES_PRESTAMO[usuario.tipo_usuario]

        # Contar préstamos actuales del usuario
        prestamos_actuales = len(
            [
                p
                for p in self.prestamos.values()
                if p.id_usuario == id_usuario and not p.fecha_devolucion
            ]
        )

        # Verificar si puede solicitar préstamo
        puede, razon = usuario.puede_solicitar_prestamo(
            configuracion, prestamos_actuales
        )
        if not puede:
            return False, razon

        # Procesar préstamo
        try:
            prestamo = Prestamo(isbn, id_usuario, configuracion.dias_prestamo)
            libro.prestar()
            self.prestamos[prestamo.id_prestamo] = prestamo

            # Agregar al historial del usuario
            usuario.historial_prestamos.append(prestamo.id_prestamo)

            self.guardar_datos()

            return (
                True,
                f"Préstamo realizado. ID: {prestamo.id_prestamo}, Vence: {prestamo.fecha_vencimiento}",
            )

        except Exception as e:
            return False, f"Error procesando préstamo: {e}"

    def devolver_libro(
        self, id_prestamo: str, calificacion: Optional[int] = None
    ) -> tuple[bool, str]:
        """Procesa la devolución de un libro"""
        if id_prestamo not in self.prestamos:
            return False, "Préstamo no encontrado"

        prestamo = self.prestamos[id_prestamo]

        if prestamo.fecha_devolucion:
            return False, "Libro ya fue devuelto"

        # Calcular multa si hay retraso
        multa = 0.0
        if prestamo.esta_vencido():
            usuario = self.usuarios[prestamo.id_usuario]
            configuracion = self.CONFIGURACIONES_PRESTAMO[usuario.tipo_usuario]
            multa = prestamo.calcular_multa(configuracion.multa_por_dia)

            if multa > 0:
                usuario.agregar_multa(multa)
                prestamo.multa_generada = multa

        # Procesar devolución
        try:
            prestamo.devolver()
            libro = self.libros[prestamo.isbn_libro]
            libro.devolver()

            # Agregar calificación si se proporciona
            if calificacion:
                libro.agregar_calificacion(calificacion)

            self.guardar_datos()

            mensaje = f"Libro devuelto correctamente"
            if multa > 0:
                mensaje += f" (Multa generada: ${multa:.2f})"

            return True, mensaje

        except Exception as e:
            return False, f"Error procesando devolución: {e}"

    def renovar_prestamo(self, id_prestamo: str) -> tuple[bool, str]:
        """Renueva un préstamo si es posible"""
        if id_prestamo not in self.prestamos:
            return False, "Préstamo no encontrado"

        prestamo = self.prestamos[id_prestamo]
        usuario = self.usuarios[prestamo.id_usuario]
        configuracion = self.CONFIGURACIONES_PRESTAMO[usuario.tipo_usuario]

        if not configuracion.puede_renovar:
            return (
                False,
                f"Tipo de usuario {usuario.tipo_usuario.value} no puede renovar",
            )

        if prestamo.renovar(configuracion.dias_prestamo):
            self.guardar_datos()
            return (
                True,
                f"Préstamo renovado. Nueva fecha de vencimiento: {prestamo.fecha_vencimiento}",
            )
        else:
            return (
                False,
                "No se puede renovar (máximo de renovaciones alcanzado o préstamo vencido)",
            )

    def obtener_prestamos_vencidos(self) -> List[Prestamo]:
        """Obtiene lista de préstamos vencidos"""
        return [
            p
            for p in self.prestamos.values()
            if p.esta_vencido() and not p.fecha_devolucion
        ]

    def procesar_multas_automaticas(self):
        """Procesa multas automáticamente para préstamos vencidos"""
        prestamos_vencidos = self.obtener_prestamos_vencidos()
        multas_procesadas = 0

        for prestamo in prestamos_vencidos:
            usuario = self.usuarios[prestamo.id_usuario]
            configuracion = self.CONFIGURACIONES_PRESTAMO[usuario.tipo_usuario]

            # Sólo procesar si no se ha generado multa antes
            if prestamo.multa_generada == 0:
                multa = prestamo.calcular_multa(configuracion.multa_por_dia)
                if multa > 0:
                    usuario.agregar_multa(multa)
                    prestamo.multa_generada = multa
                    multas_procesadas += 1

        if multas_procesadas > 0:
            self.guardar_datos()
            print(f"💰 Procesadas {multas_procesadas} multas automáticas")

    def generar_reporte_estadisticas(self) -> Dict:
        """Genera estadísticas completas del sistema"""
        total_libros = len(self.libros)
        libros_prestados = len(
            [l for l in self.libros.values() if l.estado == EstadoLibro.PRESTADO]
        )
        libros_disponibles = len(
            [l for l in self.libros.values() if l.estado == EstadoLibro.DISPONIBLE]
        )

        total_usuarios = len(self.usuarios)
        usuarios_activos = len([u for u in self.usuarios.values() if u.activo])

        prestamos_activos = len(
            [p for p in self.prestamos.values() if not p.fecha_devolucion]
        )
        prestamos_vencidos = len(self.obtener_prestamos_vencidos())

        multas_totales = sum(u.multas_pendientes for u in self.usuarios.values())

        # Libros más prestados
        libros_mas_prestados = sorted(
            self.libros.values(), key=lambda x: x.veces_prestado, reverse=True
        )[:5]

        # Usuarios más activos
        prestamos_por_usuario = {}
        for prestamo in self.prestamos.values():
            prestamos_por_usuario[prestamo.id_usuario] = (
                prestamos_por_usuario.get(prestamo.id_usuario, 0) + 1
            )

        usuarios_mas_activos = sorted(
            prestamos_por_usuario.items(), key=lambda x: x[1], reverse=True
        )[:5]

        return {
            "fecha_reporte": datetime.date.today().isoformat(),
            "libros": {
                "total": total_libros,
                "disponibles": libros_disponibles,
                "prestados": libros_prestados,
                "otros_estados": total_libros - libros_disponibles - libros_prestados,
            },
            "usuarios": {
                "total": total_usuarios,
                "activos": usuarios_activos,
                "con_multas": len(
                    [u for u in self.usuarios.values() if u.multas_pendientes > 0]
                ),
            },
            "prestamos": {
                "activos": prestamos_activos,
                "vencidos": prestamos_vencidos,
                "total_historico": len(self.prestamos),
            },
            "financiero": {"multas_pendientes": round(multas_totales, 2)},
            "top_libros": [
                {
                    "titulo": l.titulo,
                    "autor": l.autor,
                    "veces_prestado": l.veces_prestado,
                }
                for l in libros_mas_prestados
            ],
            "top_usuarios": [
                {
                    "id": uid,
                    "nombre": (
                        self.usuarios[uid].nombre if uid in self.usuarios else "N/A"
                    ),
                    "prestamos": count,
                }
                for uid, count in usuarios_mas_activos
            ],
        }

    def guardar_datos(self):
        """Guarda todos los datos en archivo JSON"""
        datos = {
            "libros": {isbn: libro.to_dict() for isbn, libro in self.libros.items()},
            "usuarios": {
                uid: usuario.to_dict() for uid, usuario in self.usuarios.items()
            },
            "prestamos": {
                pid: prestamo.to_dict() for pid, prestamo in self.prestamos.items()
            },
            "fecha_backup": datetime.datetime.now().isoformat(),
        }

        try:
            with open(self.archivo_datos, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Error guardando datos: {e}")

    def cargar_datos(self):
        """Carga datos desde archivo JSON"""
        try:
            with open(self.archivo_datos, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

            # Cargar libros
            for isbn, libro_data in datos.get("libros", {}).items():
                self.libros[isbn] = Libro.from_dict(libro_data)

            # Cargar usuarios
            for uid, usuario_data in datos.get("usuarios", {}).items():
                self.usuarios[uid] = Usuario.from_dict(usuario_data)

            # Cargar préstamos
            for pid, prestamo_data in datos.get("prestamos", {}).items():
                self.prestamos[pid] = Prestamo.from_dict(prestamo_data)

            print(
                f"📁 Datos cargados: {len(self.libros)} libros, {len(self.usuarios)} usuarios, {len(self.prestamos)} préstamos"
            )

        except FileNotFoundError:
            print("📄 Archivo de datos no encontrado. Comenzando con sistema vacío.")
        except Exception as e:
            print(f"❌ Error cargando datos: {e}")


def crear_datos_ejemplo(sistema: SistemaBiblioteca):
    """Crea datos de ejemplo para probar el sistema"""
    # Libros de ejemplo
    libros_ejemplo = [
        Libro(
            "9780134685991",
            "Effective Python",
            "Brett Slatkin",
            "Addison-Wesley",
            2019,
            "Programación",
        ),
        Libro(
            "9781593279509",
            "Automate the Boring Stuff with Python",
            "Al Sweigart",
            "No Starch Press",
            2019,
            "Programación",
        ),
        Libro(
            "9780135917466",
            "The Pragmatic Programmer",
            "David Thomas",
            "Addison-Wesley",
            2019,
            "Programación",
        ),
        Libro(
            "9781491946008",
            "Fluent Python",
            "Luciano Ramalho",
            "O'Reilly",
            2015,
            "Programación",
        ),
        Libro(
            "9780596007126",
            "Beautiful Soup",
            "Leonard Richardson",
            "O'Reilly",
            2004,
            "Web Scraping",
        ),
    ]

    # Usuarios de ejemplo
    usuarios_ejemplo = [
        Usuario(
            "EST001",
            "Ana García",
            "ana.garcia@email.com",
            TipoUsuario.ESTUDIANTE,
            "555-0001",
        ),
        Usuario(
            "PROF01",
            "Dr. Carlos López",
            "carlos.lopez@email.com",
            TipoUsuario.PROFESOR,
            "555-0002",
        ),
        Usuario(
            "MEM001",
            "María Rodriguez",
            "maria.rodriguez@email.com",
            TipoUsuario.MIEMBRO_GENERAL,
            "555-0003",
        ),
        Usuario(
            "ADM001",
            "Luis Admin",
            "admin@biblioteca.com",
            TipoUsuario.ADMINISTRADOR,
            "555-0000",
        ),
    ]

    # Agregar datos
    for libro in libros_ejemplo:
        sistema.agregar_libro(libro)

    for usuario in usuarios_ejemplo:
        sistema.agregar_usuario(usuario)

    print("✅ Datos de ejemplo creados")


def menu_principal():
    """Menú principal del sistema de biblioteca"""
    sistema = SistemaBiblioteca()

    print("📚 ¡Bienvenido al Sistema de Biblioteca!")

    while True:
        print("\n" + "=" * 60)
        print("📚 SISTEMA DE BIBLIOTECA")
        print("=" * 60)
        print("📖 LIBROS:")
        print("  1. Agregar libro")
        print("  2. Buscar libros")
        print("  3. Listar todos los libros")

        print("\n👤 USUARIOS:")
        print("  4. Registrar usuario")
        print("  5. Buscar usuarios")
        print("  6. Listar usuarios")

        print("\n📋 PRÉSTAMOS:")
        print("  7. Realizar préstamo")
        print("  8. Devolver libro")
        print("  9. Renovar préstamo")
        print("  10. Ver préstamos activos")
        print("  11. Ver préstamos vencidos")

        print("\n💰 MULTAS:")
        print("  12. Procesar multas automáticas")
        print("  13. Pagar multa")
        print("  14. Ver usuarios con multas")

        print("\n📊 REPORTES:")
        print("  15. Estadísticas generales")
        print("  16. Crear datos de ejemplo")

        print("\n🚪 17. Salir")
        print("=" * 60)

        try:
            opcion = input("🎯 Selecciona una opción (1-17): ").strip()

            if opcion == "1":
                # Agregar libro
                print("\n📖 AGREGAR NUEVO LIBRO")
                print("-" * 30)

                isbn = input("ISBN (10 o 13 dígitos): ").strip()
                titulo = input("Título: ").strip()
                autor = input("Autor: ").strip()
                editorial = input("Editorial (opcional): ").strip()

                try:
                    año = input("Año de publicación (opcional): ").strip()
                    año_pub = int(año) if año else None
                except ValueError:
                    año_pub = None

                genero = input("Género (opcional): ").strip()

                try:
                    paginas = input("Número de páginas (opcional): ").strip()
                    num_paginas = int(paginas) if paginas else 0
                except ValueError:
                    num_paginas = 0

                try:
                    libro = Libro(
                        isbn, titulo, autor, editorial, año_pub, genero, num_paginas
                    )
                    sistema.agregar_libro(libro)
                except Exception as e:
                    print(f"❌ Error: {e}")

            elif opcion == "2":
                # Buscar libros
                print("\n🔍 BUSCAR LIBROS")
                print("-" * 20)
                print("Buscar por:")
                print("1. Título")
                print("2. Autor")
                print("3. ISBN")
                print("4. Género")

                campo_opcion = input("Selecciona campo (1-4): ").strip()
                campos = {"1": "titulo", "2": "autor", "3": "isbn", "4": "genero"}
                campo = campos.get(campo_opcion, "titulo")

                termino = input(f"Término de búsqueda: ").strip()

                if termino:
                    resultados = sistema.buscar_libros(termino, campo)

                    if resultados:
                        print(f"\n📚 Encontrados {len(resultados)} libros:")
                        for i, libro in enumerate(resultados, 1):
                            print(f"  {i}. {libro}")
                    else:
                        print("❌ No se encontraron libros")

            elif opcion == "3":
                # Listar libros
                if not sistema.libros:
                    print("📚 No hay libros registrados")
                else:
                    print(f"\n📚 TODOS LOS LIBROS ({len(sistema.libros)})")
                    print("-" * 50)

                    for libro in sistema.libros.values():
                        print(f"  {libro}")
                        print(f"    📊 Prestado {libro.veces_prestado} veces")
                        if libro.calificacion_promedio > 0:
                            print(
                                f"    ⭐ Calificación: {libro.calificacion_promedio:.1f}/5"
                            )
                        print()

            elif opcion == "4":
                # Registrar usuario
                print("\n👤 REGISTRAR NUEVO USUARIO")
                print("-" * 30)

                id_usuario = input("ID de usuario: ").strip()
                nombre = input("Nombre completo: ").strip()
                email = input("Email: ").strip()

                print("Tipo de usuario:")
                print("1. Estudiante")
                print("2. Profesor")
                print("3. Miembro general")
                print("4. Administrador")

                tipo_opcion = input("Selecciona tipo (1-4): ").strip()
                tipos = {
                    "1": TipoUsuario.ESTUDIANTE,
                    "2": TipoUsuario.PROFESOR,
                    "3": TipoUsuario.MIEMBRO_GENERAL,
                    "4": TipoUsuario.ADMINISTRADOR,
                }
                tipo_usuario = tipos.get(tipo_opcion, TipoUsuario.MIEMBRO_GENERAL)

                telefono = input("Teléfono (opcional): ").strip()

                try:
                    usuario = Usuario(id_usuario, nombre, email, tipo_usuario, telefono)
                    sistema.agregar_usuario(usuario)
                except Exception as e:
                    print(f"❌ Error: {e}")

            elif opcion == "7":
                # Realizar préstamo
                print("\n📋 REALIZAR PRÉSTAMO")
                print("-" * 25)

                isbn = input("ISBN del libro: ").strip()
                id_usuario = input("ID del usuario: ").strip()

                exito, mensaje = sistema.prestar_libro(isbn, id_usuario)

                if exito:
                    print(f"✅ {mensaje}")
                else:
                    print(f"❌ {mensaje}")

            elif opcion == "8":
                # Devolver libro
                print("\n📚 DEVOLVER LIBRO")
                print("-" * 20)

                id_prestamo = input("ID del préstamo: ").strip()

                calificacion_input = input(
                    "Calificación del libro (1-5, opcional): "
                ).strip()
                calificacion = None

                if calificacion_input.isdigit():
                    cal = int(calificacion_input)
                    if 1 <= cal <= 5:
                        calificacion = cal

                exito, mensaje = sistema.devolver_libro(id_prestamo, calificacion)

                if exito:
                    print(f"✅ {mensaje}")
                else:
                    print(f"❌ {mensaje}")

            elif opcion == "10":
                # Ver préstamos activos
                prestamos_activos = [
                    p for p in sistema.prestamos.values() if not p.fecha_devolucion
                ]

                if not prestamos_activos:
                    print("📋 No hay préstamos activos")
                else:
                    print(f"\n📋 PRÉSTAMOS ACTIVOS ({len(prestamos_activos)})")
                    print("-" * 50)

                    for prestamo in prestamos_activos:
                        usuario = sistema.usuarios.get(prestamo.id_usuario)
                        libro = sistema.libros.get(prestamo.isbn_libro)

                        estado_venc = (
                            "⚠️ VENCIDO" if prestamo.esta_vencido() else "🟢 Vigente"
                        )

                        print(f"  {prestamo}")
                        if usuario:
                            print(f"    👤 Usuario: {usuario.nombre}")
                        if libro:
                            print(f"    📖 Libro: {libro.titulo}")
                        print(f"    {estado_venc}")
                        print()

            elif opcion == "15":
                # Estadísticas
                stats = sistema.generar_reporte_estadisticas()

                print("\n📊 ESTADÍSTICAS DEL SISTEMA")
                print("=" * 40)
                print(f"📅 Fecha: {stats['fecha_reporte']}")

                print(f"\n📚 LIBROS:")
                print(f"  Total: {stats['libros']['total']}")
                print(f"  Disponibles: {stats['libros']['disponibles']}")
                print(f"  Prestados: {stats['libros']['prestados']}")

                print(f"\n👥 USUARIOS:")
                print(f"  Total: {stats['usuarios']['total']}")
                print(f"  Activos: {stats['usuarios']['activos']}")
                print(f"  Con multas: {stats['usuarios']['con_multas']}")

                print(f"\n📋 PRÉSTAMOS:")
                print(f"  Activos: {stats['prestamos']['activos']}")
                print(f"  Vencidos: {stats['prestamos']['vencidos']}")
                print(f"  Total histórico: {stats['prestamos']['total_historico']}")

                print(f"\n💰 FINANCIERO:")
                print(
                    f"  Multas pendientes: ${stats['financiero']['multas_pendientes']}"
                )

                if stats["top_libros"]:
                    print(f"\n🏆 TOP LIBROS MÁS PRESTADOS:")
                    for i, libro in enumerate(stats["top_libros"], 1):
                        print(
                            f"  {i}. '{libro['titulo']}' - {libro['veces_prestado']} veces"
                        )

            elif opcion == "16":
                # Crear datos de ejemplo
                confirmacion = input(
                    "⚠️ ¿Crear datos de ejemplo? Esto agregará libros y usuarios de prueba (s/N): "
                )

                if confirmacion.lower() in ["s", "si", "sí"]:
                    crear_datos_ejemplo(sistema)

            elif opcion == "17":
                # Salir
                sistema.guardar_datos()
                print("\n💾 Datos guardados")
                print("📚 ¡Gracias por usar el Sistema de Biblioteca!")
                print("📖 ¡Que tengas un buen día de lectura!")
                break

            else:
                print("❌ Opción no válida. Selecciona una opción del 1 al 17")

        except KeyboardInterrupt:
            print("\n\n⚠️ Programa interrumpido")
            sistema.guardar_datos()
            print("💾 Datos guardados")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

        # Pausa para leer resultados
        if opcion != "17":
            input("\n📥 Presiona Enter para continuar...")


if __name__ == "__main__":
    menu_principal()
