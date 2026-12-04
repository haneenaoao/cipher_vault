# Cipher Vault 🔐

A modular Python CLI application for encrypting, decrypting, and managing secret messages using object-oriented programming and persistent CSV storage.

## Features
- **Base Cipher (`Base_cipher`)**: Encrypts and decrypts messages using a customizable character shift.
- **Advanced Cipher (`Advanced_cipher`)**: Inherits from `Base_cipher` and adds keyword-based cipher transformations.
- **Persistent Storage (`csv_handler.py`)**: Saves and reloads encrypted/decrypted messages across sessions using CSV files.
- **Automated Testing (`test_cipher.py`)**: Validates encryption/decryption logic, inheritance, error handling (`ValueError`), and CSV round-trip persistence.

## Project Structure
- `main.py` — Interactive command-line interface and session manager.
- `classes.py` — Core `Base_cipher` and `Advanced_cipher` classes.
- `csv_handler.py` — CSV reading and writing utilities.
- `test_cipher.py` — Automated test suite.
## Example
Encrypting `"hello"` with a shift of `3` using `Base_cipher` produces `"khoor"`, while encrypting with the child class `Advanced_cipher` (using a shift and a keyword) applies an additional keyword transformation (for example, `"hhglb"`).

## Requirements
- Python 3.x (see `requirements.txt` for environment packages).
- 
## How to Run
1. Run the main application:
   ```bash
   python main.py
   ```
2. Run the test suite:
   ```bash
   python test_cipher.py
   ```
