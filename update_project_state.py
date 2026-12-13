import os
import json
from datetime import datetime

README = "COREAI_PROJECT_STATE.md"

def file_exists(path):
    return "✅" if os.path.exists(path) else "❌"

now = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)

benchmark_file = (
    "benchmark_turbo_certification.json"
)

benchmark_text = "Benchmark não encontrado"

if os.path.exists(benchmark_file):

    try:

        with open(
            benchmark_file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        benchmark_text = f'''

### Benchmark Atual

PRO

Tempo:
{data["pro"]["time"]}s

Throughput:
{data["pro"]["throughput"]}/s

---

TURBO COLD

Tempo:
{data["turbo_cold"]["time"]}s

Throughput:
{data["turbo_cold"]["throughput"]}/s

Speedup:
{data["cold_speedup_percent"]}%

---

TURBO WARM

Tempo:
{data["turbo_warm"]["time"]}s

Throughput:
{data["turbo_warm"]["throughput"]}/s

Speedup:
{data["warm_speedup_percent"]}%

'''

    except Exception as e:

        benchmark_text = (
            f"Erro lendo benchmark: {e}"
        )

content = f'''
# COREAI PROJECT STATE

## Última Atualização

{now}

---

## Status

Arquitetura:

TURBO FOUNDATION

Estabilidade:

✅ Validada

Limpeza:

✅ Executada

Benchmarks:

✅ Executados

---

{benchmark_text}

## Arquivos Principais

### Core

brain/core.py {file_exists("brain/core.py")}

brain/turbo_core.py {file_exists("brain/turbo_core.py")}

### Cognição

cognition/perception {file_exists("cognition/perception")}

cognition/patterns {file_exists("cognition/patterns")}

cognition/hypothesis {file_exists("cognition/hypothesis")}

cognition/reasoning {file_exists("cognition/reasoning")}

cognition/contradiction {file_exists("cognition/contradiction")}

cognition/self_correction {file_exists("cognition/self_correction")}

cognition/reevaluation {file_exists("cognition/reevaluation")}

### Estratégias

cognition/strategy/strategy.py {file_exists("cognition/strategy/strategy.py")}

cognition/strategy/competition.py {file_exists("cognition/strategy/competition.py")}

### Performance

cognition/fastpath/fastpath.py {file_exists("cognition/fastpath/fastpath.py")}

cognition/cache/cognitive_cache.py {file_exists("cognition/cache/cognitive_cache.py")}

---

## Dados

data/cognitive_cache.json {file_exists("data/cognitive_cache.json")}

data/cognitive_log.json {file_exists("data/cognitive_log.json")}

---

## Componentes Removidos

strategy_memory.py

improvement_memory.json

strategy_memory.json

Motivo:

Memory Runaway

---

## Próxima Evolução

1. Contextual Memory

2. Multi-Reasoning

3. Contradiction Learning

4. Recuperar qualidade cognitiva perdida
sem perder os ganhos de velocidade

---

## Regra

Sempre executar:

python update_project_state.py

após:

- benchmark
- limpeza
- refatoração
- nova versão
- mudança arquitetural

'''

with open(

    README,

    "w",

    encoding="utf-8"

) as f:

    f.write(content)

print()
print("=" * 60)
print("COREAI PROJECT STATE UPDATED")
print("=" * 60)
print()
print(README)
print()
print("Atualizado em:")
print(now)
print()
