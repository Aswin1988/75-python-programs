"""Quiz Scoring Function."""

def score_quiz(answers, key):
    if len(answers) != len(key):
        raise ValueError("Answer counts must match")
    score = 0
    for answer, correct in zip(answers, key):
        if answer == correct:
            score += 1
    return score

print(score_quiz(["A", "C", "B"], ["A", "B", "B"]))
