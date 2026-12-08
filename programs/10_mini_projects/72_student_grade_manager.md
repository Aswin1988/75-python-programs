# 72. Student Grade Manager

## Goal
Student Grade Manager.

## How it works
A dictionary of lists groups marks by student; sum and len compute averages.

## Code
```python
grades = {"Sam": [80, 90], "Mira": [94, 96]}
for name, scores in grades.items():
    print(f"{name}: {sum(scores) / len(scores):.1f}")
```

## Run it
```bash
python programs/10_mini_projects/72_student_grade_manager.py
```

## Example output
The output below excludes input prompts.

```text
Sam: 85.0
Mira: 95.0
```

## Try it yourself
Add a new student.
