from classes import Base_cipher, Advanced_cipher
from csv_handler import save_to_csv, load_from_csv
def ask_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid whole number.")
def show_log(messages_log):
    if not messages_log:
        print("No saved messages found.")
        return
    for idx,cipher_obj in messages_log.items():
        status="Encrypted" if cipher_obj.is_encrypted else "Decrypted"
        print(f"[{idx}] {cipher_obj.cipher_type},{status},Text: {cipher_obj.get_text()}")
def print_menu():
    print("\n=== Cipher Vault Menu ===")
    print("1. Create & Encrypt a message")
    print("2. Decrypt a saved message")
    print("3. View saved messages")
    print("4. Save message to CSV")
    print("5. Load messages from CSV")
    print("0. Exit")
def main():
    messages_log=load_from_csv()
    while True:
        print_menu()
        choice=ask_int("Choose an option: ")
        if choice==1:
            