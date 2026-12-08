# 47. Generate a Password

## Goal
Generate a Password.

## How it works
`secrets.choice()` selects a letter or digit each time. The program joins 20 selections into a string and prints it.

## Code
```python
import secrets
import string

alphabet = string.ascii_letters + string.digits
password = "".join(secrets.choice(alphabet) for _ in range(20))
print(password)
```

## Run it
```bash
python programs/06_functions/47_generate_a_password.py
```

## Example output
The program prints one line containing 20 random letters and digits. The result can vary each time.

## Try it yourself
Include punctuation in the alphabet.
