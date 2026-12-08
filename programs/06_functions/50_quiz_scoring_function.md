# 50. Quiz Scoring Function

## Goal
Quiz Scoring Function.

## How it works
zip pairs corresponding items; equality adds to a score.

## Code
```python
def score_quiz(answers, key):
    if len(answers) != len(key):
        raise ValueError("Answer counts must match")
    score = 0
    for answer, correct in zip(answers, key):
        if answer == correct:
            score += 1
    return score

print(score_quiz(["A", "C", "B"], ["A", "B", "B"]))
```

## Run it
```bash
python programs/06_functions/50_quiz_scoring_function.py
```

## Example output
The output below excludes input prompts.

```text
2
```

## Try it yourself
Try a different set of answers.
