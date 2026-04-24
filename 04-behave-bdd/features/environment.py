"""
Environment configuration para Behave - Módulo 4
===============================================

Configura el entorno de ejecución para los tests de Behave.
"""

import json
import sys
from datetime import datetime
from pathlib import Path


def _reconfigurar_stdio_utf8() -> None:
    """En Windows, stdout suele ser cp1252 y revienta con emojis.

    Reconfigura stdout/stderr a UTF-8 si el stream lo permite.
    """
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def before_all(context):
    """Se ejecuta antes de todas las features"""
    _reconfigurar_stdio_utf8()
    print("\n🚀 Iniciando suite de testing BDD - Módulo 4")

    # Configurar contexto global
    context.base_path = Path.cwd()
    context.test_results = []
    context.start_time = datetime.now()

    # Configuración por defecto
    context.config = {"timeout": 30, "debug": True, "screenshot_on_failure": False}

    # Cargar configuración si existe
    config_file = Path("features/config.json")
    if config_file.exists():
        try:
            with open(config_file, "r", encoding="utf-8") as f:
                custom_config = json.load(f)
                context.config.update(custom_config)
        except Exception as e:
            print(f"⚠️  No se pudo cargar configuración: {e}")


def before_feature(context, feature):
    """Se ejecuta antes de cada feature"""
    print(f"\n📋 Ejecutando feature: {feature.name}")
    context.feature_start = datetime.now()
    context.feature_scenarios = {"passed": 0, "failed": 0}


def before_scenario(context, scenario):
    """Se ejecuta antes de cada scenario"""
    context.scenario_start = datetime.now()

    # Log del scenario
    tags_str = ", ".join(scenario.tags) if scenario.tags else "sin tags"
    print(f"  🔄 Scenario: {scenario.name} ({tags_str})")

    # Configuración específica por tags
    if "debug" in scenario.tags:
        context.debug_mode = True
    else:
        context.debug_mode = context.config.get("debug", False)

    if "slow" in scenario.tags:
        context.timeout = 60  # Mayor timeout para tests lentos
    else:
        context.timeout = context.config.get("timeout", 30)


def after_scenario(context, scenario):
    """Se ejecuta después de cada scenario"""
    duration = (datetime.now() - context.scenario_start).total_seconds()

    # Actualizar contadores
    if scenario.status == "passed":
        context.feature_scenarios["passed"] += 1
        status_icon = "✅"
    else:
        context.feature_scenarios["failed"] += 1
        status_icon = "❌"

    # Log resultado
    print(f"    {status_icon} {scenario.name} ({duration:.2f}s)")

    # Guardar resultado para reporte final
    result = {
        "scenario": scenario.name,
        "feature": scenario.feature.name,
        "status": scenario.status.name,
        "duration": duration,
        "tags": list(scenario.tags),
        "timestamp": datetime.now().isoformat(),
    }
    context.test_results.append(result)

    # Debug info en caso de fallo
    if scenario.status == "failed" and context.debug_mode:
        print(f"    🔍 Debug info: Status = {scenario.status}")
        if hasattr(context, "exception"):
            print(f"    Exception: {context.exception}")


def after_feature(context, feature):
    """Se ejecuta después de cada feature"""
    duration = (datetime.now() - context.feature_start).total_seconds()

    passed = context.feature_scenarios["passed"]
    failed = context.feature_scenarios["failed"]
    total = passed + failed

    success_rate = (passed / total) * 100 if total > 0 else 0

    print(f"\n📊 Feature '{feature.name}' completada:")
    print(f"    ✅ Passed: {passed}")
    print(f"    ❌ Failed: {failed}")
    print(f"    📊 Success rate: {success_rate:.1f}%")
    print(f"    ⏱️  Duration: {duration:.1f}s")


def after_all(context):
    """Se ejecuta después de todas las features"""
    total_duration = (datetime.now() - context.start_time).total_seconds()

    # Estadísticas finales
    total_scenarios = len(context.test_results)
    passed_scenarios = len([r for r in context.test_results if r["status"] == "passed"])
    failed_scenarios = total_scenarios - passed_scenarios

    print(f"\n{'=' * 60}")
    print(f"📊 REPORTE FINAL - MÓDULO 4 BDD TESTING")
    print(f"{'=' * 60}")
    print(f"⏱️  Duración total: {total_duration:.1f}s")
    print(f"📈 Scenarios ejecutados: {total_scenarios}")
    print(f"✅ Scenarios exitosos: {passed_scenarios}")
    print(f"❌ Scenarios fallidos: {failed_scenarios}")

    if total_scenarios > 0:
        success_rate = (passed_scenarios / total_scenarios) * 100
        print(f"🎯 Tasa de éxito: {success_rate:.1f}%")

    # Estadísticas por feature
    features = {}
    for result in context.test_results:
        feature = result["feature"]
        if feature not in features:
            features[feature] = {"passed": 0, "failed": 0}
        features[feature][result["status"]] += 1

    print(f"\n📋 Resumen por feature:")
    for feature, stats in features.items():
        total = stats["passed"] + stats["failed"]
        rate = (stats["passed"] / total) * 100 if total > 0 else 0
        print(f"  • {feature}: {stats['passed']}/{total} ({rate:.1f}%)")

    # Estadísticas por tags
    tag_stats = {}
    for result in context.test_results:
        for tag in result["tags"]:
            if tag not in tag_stats:
                tag_stats[tag] = {"passed": 0, "failed": 0}
            tag_stats[tag][result["status"]] += 1

    if tag_stats:
        print(f"\n🏷️  Estadísticas por tags:")
        for tag, stats in sorted(tag_stats.items()):
            total = stats["passed"] + stats["failed"]
            rate = (stats["passed"] / total) * 100 if total > 0 else 0
            print(f"  • @{tag}: {stats['passed']}/{total} ({rate:.1f}%)")

    # Scenarios más lentos
    slowest = sorted(context.test_results, key=lambda x: x["duration"], reverse=True)[
        :3
    ]
    if slowest:
        print(f"\n⏰ Scenarios más lentos:")
        for i, result in enumerate(slowest, 1):
            print(f"  {i}. {result['scenario']}: {result['duration']:.2f}s")

    # Guardar reporte en archivo JSON
    report_data = {
        "summary": {
            "total_duration": total_duration,
            "total_scenarios": total_scenarios,
            "passed_scenarios": passed_scenarios,
            "failed_scenarios": failed_scenarios,
            "success_rate": (
                (passed_scenarios / total_scenarios * 100) if total_scenarios > 0 else 0
            ),
        },
        "features": features,
        "tags": tag_stats,
        "detailed_results": context.test_results,
        "execution_info": {
            "start_time": context.start_time.isoformat(),
            "end_time": datetime.now().isoformat(),
            "config": context.config,
        },
    }

    report_file = Path("behave_report.json")
    try:
        with open(report_file, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2, ensure_ascii=False)
        print(f"\n💾 Reporte guardado en: {report_file.absolute()}")
    except Exception as e:
        print(f"\n⚠️  No se pudo guardar el reporte: {e}")

    print(f"\n{'=' * 60}")
    print("🎉 Ejecución de tests completada!")
    print(f"{'=' * 60}")
