# 🔑 Password Generator (Python + Tkinter) 🔑

A simple desktop app built with **Python** and **Tkinter** that generates strong, random passwords.  
You can set the password length, generate a new one, and copy it to your clipboard with one click.

---

## Features
- Adjustable password length (default = 28)
- Uses uppercase, lowercase, numbers, and punctuation
- One-click **Copy to Clipboard**
- GUI built with Tkinter

---

## Installation & Setup

### 1. Clone this repository
git clone https://github.com/yourusername/password_generator.git
cd password_generator

### 2. (Optional) Create a virtual environment

python3 -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows


### 3. Install dependencies

This project only uses Python’s standard library (no external packages).


### Usage

Run the script from the terminal:
python3 pass_gen.py

On some macOS setups, you may need:
pythonw pass_gen.py

A window will open where you can:
	1.	Enter a desired password length.
	2.	Click Generate Password.
	3.	Copy the result with Copy.