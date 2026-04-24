"""Task Manager Mobile - capa cliente y UI para apps moviles.

Este paquete agrupa todo lo que vive del lado del cliente (lo que
correria en un dispositivo Android o en un emulador):

- ``client``: SDK Python que envuelve la API REST. Lo usa la app mobile
  (Kivy/Buildozer/Beeware o Java/Kotlin via Chaquopy) y los tests BDD
  que validan el contrato API-mobile sin requerir un dispositivo real.
- ``app``: Page Objects estilo Appium que abstraen las pantallas de la
  app movil. Permiten escribir tests UI portables que pueden correr
  contra un emulador real (CI nightly) o contra un WebDriver de prueba
  inyectado (CI rapido / local sin Android SDK).
"""

__version__ = "0.1.0"
