"""Simple Quiz Game."""

questions = [("2 + 2? ", "4"), ("Clear daytime sky color? ", "blue")]
score = 0
for question, answer in questions:
    if input(question).strip().lower() == answer:
        score += 1
print(f"Score: {score}/{len(questions)}")
