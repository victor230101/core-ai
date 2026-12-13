import os
import shutil
from datetime import datetime

timestamp = datetime.now().strftime(
    "%Y%m%d_%H%M%S"
)

backup_root = f"archive/cleanup_{timestamp}"

os.makedirs(
    backup_root,
    exist_ok=True
)

files_to_archive = [

    "test_core_final_patch.py",

    "test_core_final_fix.py",

    "test_core_v1_pro.py",

    "test_fastpath.py",

    "test_cache.py",

    "test_turbo_v01.py",

    "benchmark_v1_pro.py",

    "benchmark_pro_vs_turbo.py",

    "benchmark_scientific_turbo.py",

    "benchmark_turbo_certification.py"

]

data_to_archive = [

    "data/improvement_memory.json",

    "data/strategy_memory.json"

]

archived = []
missing = []

def archive_file(path):

    if not os.path.exists(path):

        missing.append(path)
        return

    target = os.path.join(

        backup_root,

        os.path.basename(path)

    )

    shutil.move(
        path,
        target
    )

    archived.append(path)

for file in files_to_archive:

    archive_file(file)

for file in data_to_archive:

    archive_file(file)

report = os.path.join(

    backup_root,

    "cleanup_report.txt"

)

with open(

    report,

    "w",

    encoding="utf-8"

) as f:

    f.write(
        "COREAI CLEANUP REPORT\n\n"
    )

    f.write(
        f"BACKUP: {backup_root}\n\n"
    )

    f.write(
        "ARCHIVED FILES:\n"
    )

    for item in archived:

        f.write(
            f" - {item}\n"
        )

    f.write("\n")

    f.write(
        "NOT FOUND:\n"
    )

    for item in missing:

        f.write(
            f" - {item}\n"
        )

print()
print("=" * 70)
print("COREAI SAFE CLEANUP")
print("=" * 70)

print()

print("ARCHIVED:")
print(len(archived))

print()

for item in archived:

    print(item)

print()

print("NOT FOUND:")
print(len(missing))

print()

for item in missing:

    print(item)

print()

print("BACKUP LOCATION:")
print(backup_root)

print()

print("REPORT:")
print(report)

print()

print("=" * 70)
print("PROJECT KEPT")
print("=" * 70)

print()

print("brain/core.py")
print("brain/turbo_core.py")

print()

print("cognition/perception")
print("cognition/patterns")
print("cognition/hypothesis")
print("cognition/reasoning")
print("cognition/contradiction")
print("cognition/self_correction")
print("cognition/reevaluation")

print()

print("cognition/strategy/strategy.py")
print("cognition/strategy/competition.py")

print()

print("cognition/fastpath/fastpath.py")
print("cognition/cache/cognitive_cache.py")

print()

print("data/cognitive_cache.json")
print("data/cognitive_log.json")

print()

print("=" * 70)
print("CLEANUP FINISHED")
print("=" * 70)

