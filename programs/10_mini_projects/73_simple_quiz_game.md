# 73. Simple Quiz Game

## Goal
Simple Quiz Game.

## How it works
A list of question-answer pairs drives a loop and running score.

## Code
```python
questions = [("2 + 2? ", "4"), ("Clear daytime sky color? ", "blue")]
score = 0
for question, answer in questions:
    if input(question).strip().lower() == answer:
        score += 1
print(f"Score: {score}/{len(questions)}")
```

## Run it
```bash
python programs/10_mini_projects/73_simple_quiz_game.py
```

Enter these values in order: `4`, `blue`.

## Example output
The output below excludes input prompts.

```text
Score: 2/2
```

## Try it yourself
Add a third question.
