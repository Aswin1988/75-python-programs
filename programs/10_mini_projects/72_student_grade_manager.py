"""Student Grade Manager."""

grades = {"Sam": [80, 90], "Mira": [94, 96]}
for name, scores in grades.items():
    print(f"{name}: {sum(scores) / len(scores):.1f}")
