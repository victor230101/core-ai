from pathlib import Path

path = Path("brain/turbo_core_v11.py")

text = path.read_text(
    encoding="utf-8"
)

marker = '''
        self.bus.set(
            "winner",
            mr["winner"]
        )
'''

injection = '''
        self.bus.set(
            "winner",
            mr["winner"]
        )

        synthetic_gain = round(
            confidence * 10,
            2
        )

        self.memory.update(
            context,
            winner_strategy,
            synthetic_gain
        )
'''

text = text.replace(
    marker,
    injection
)

path.write_text(
    text,
    encoding="utf-8"
)

print()
print("CONTEXT LEARNING PATCH APPLIED")
print()
