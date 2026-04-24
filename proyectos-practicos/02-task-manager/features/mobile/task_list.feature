# Task Manager Mobile - BDD Features para la pantalla de lista
# Estos escenarios validan la pantalla principal usando page objects
# con un driver simulado (FakeAppiumDriver). Pueden re-ejecutarse
# contra Appium real cambiando la fixture en environment.py.

Feature: Mobile - Lista de tareas
    Como usuario de la app movil
    Quiero ver mis tareas en la pantalla principal
    Para tener vision rapida de pendientes y completadas

    @mobile @smoke
    Scenario: La pantalla muestra empty state cuando no hay tareas
        Given el dispositivo movil arranca sin tareas locales
        When abro la app de Task Manager
        Then veo la pantalla de lista de tareas
        And veo un empty state indicando que no hay tareas

    @mobile
    Scenario: La pantalla lista las tareas existentes
        Given el dispositivo movil arranca con las siguientes tareas locales:
            | titulo               |
            | Comprar cafe         |
            | Escribir reporte Q1  |
            | Llamar al doctor     |
        When abro la app de Task Manager
        Then veo la pantalla de lista de tareas
        And la lista muestra 3 tareas
        And la lista contiene la tarea "Comprar cafe"
        And la lista contiene la tarea "Escribir reporte Q1"
        And la lista contiene la tarea "Llamar al doctor"
