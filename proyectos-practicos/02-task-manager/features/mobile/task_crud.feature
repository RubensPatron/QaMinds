# Task Manager Mobile - BDD Features para CRUD desde la app
# Validan que el formulario de crear tarea funciona y que la nueva
# tarea aparece en la lista al volver.

Feature: Mobile - CRUD de tareas
    Como usuario de la app movil
    Quiero crear, ver y cancelar tareas desde la UI
    Para gestionar mis pendientes sin salir de la app

    Background:
        Given el dispositivo movil arranca sin tareas locales
        And abro la app de Task Manager

    @mobile @smoke
    Scenario: Crear una nueva tarea desde la app
        When toco el boton "crear tarea"
        And escribo "Pagar internet" en el campo titulo
        And escribo "vence el 30" en el campo descripcion
        And selecciono prioridad "high"
        And toco guardar
        Then veo la pantalla de lista de tareas
        And la lista contiene la tarea "Pagar internet"

    @mobile
    Scenario: Cancelar la creacion no agrega la tarea
        When toco el boton "crear tarea"
        And escribo "No deberia guardarse" en el campo titulo
        And toco cancelar
        Then veo la pantalla de lista de tareas
        And la lista no contiene la tarea "No deberia guardarse"

    @mobile
    Scenario: Validacion de prioridad invalida en cliente
        When toco el boton "crear tarea"
        And intento seleccionar prioridad "urgentisima"
        Then la app rechaza la prioridad invalida
