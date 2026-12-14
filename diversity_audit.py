from cognition.strategic_memory.profile_learning import StrategicProfileLearning
from cognition.strategic_memory.mutation_learning import MutationLearning

profiles = StrategicProfileLearning().ranking()

mutations = MutationLearning().ranking()

print()

print("=" * 70)

print("DIVERSITY AUDIT")

print("=" * 70)

print()

print("PROFILES")

print()

for p in profiles:

    print(p)

print()

print("MUTATIONS")

print()

for m in mutations:

    print(m)

