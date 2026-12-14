from brain.unified_cognitive_orchestrator import UnifiedCognitiveOrchestrator

engine = UnifiedCognitiveOrchestrator()

result = engine.run(

    "mixed_growth_anomaly",

    "Analisar crescimento e anomalia",

    0.94

)

print()
print("=" * 70)
print("V1.6.2 DRIFT + ENSEMBLE VALIDATION")
print("=" * 70)
print()

print("ENSEMBLE")
print(result["metadata"].get("cognitive_ensemble"))

print()
print("WINNER")
print(result["reasoning"]["winner"])

print()
print("RUNNER_UP")
print(result["reasoning"].get("runner_up"))

print()
print("MARGIN")
print(result["reasoning"].get("decision_margin"))

print()
print("QUALITY")
print(result["reasoning"].get("decision_quality"))

print()
print("ENSEMBLE SYNTHESIS")
print(result["synthesis"].get("ensemble_synthesis"))

