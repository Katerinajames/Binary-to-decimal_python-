# Python Number System Examples

A Python project with examples converting numbers between number systems.

---

#  binary_to_decimal.py

A Python program that converts a binary number to decimal.

### How It Works

The program asks for a binary number as text and converts it with `int(binary, 2)`, where `2` is the base. If the user enters something that is not a binary number, it asks again.

### Features

- Conversion with `int(binary, 2)`
- Error handling with `try / except ValueError`
- Input validation loop with `while True` and `break`
- Formatted output with `%d`

### How to Run

```bash
python binary_to_decimal.py
```

### Example

```
Convert a binary number to decimal
Enter a binary number:102
Try again, a binary number has only 0 and 1
Enter a binary number:1010
Our decimal number is 10
```

## Project Structure

```
.
├── binary_to_decimal.py
└── README.md
```
