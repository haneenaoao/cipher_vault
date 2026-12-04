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
            try:
                text=input("enter message text: ")
                shift=ask_int("enter shift value: ")
                cipher_choice=ask_int("cipher_type(1=Base/shift, 2=Advanced/keyword): ")
                if cipher_choice==2:
                    keyword=input("enter keyword")
                    cipher_obj=Advanced_cipher(text,shift,keyword=keyword)
                else:
                    cipher_obj=Base_cipher(text,shift)
                encrypted_text=cipher_obj.encrypt()
                next_id=max(messages_log.keys(),default=0)+1
                messages_log[next_id]=cipher_obj
                print(f"Encrypted[{next_id}]={encrypted_text}")
            except ValueError as e:
                print(f"error {e}")
        elif choice==2:
            if not messages_log:
                print("no saved messages to  decrypt.")
                continue
            show_log(messages_log)
            msg_id=ask_int("enter message id to decrypted: ")
            cipher_obj=messages_log.get(msg_id)
            if cipher_obj is None:
                print("message id not found")
            else:
                try:
                    decrypted_text=cipher_obj.decrypt()
                    print(f"decrypted[{msg_id}]={decrypted_text}")
                except ValueError as e:
                    print(f"error {e}")
        elif choice==3:
            show_log(messages_log)
        elif choice==4:
            if not messages_log:
                print("no saved messages to save.")
                continue
            show_log(messages_log)
            msg_id=ask_int("enter message id to save: ")
            cipher_obj=messages_log.get(msg_id)
            if cipher_obj is None:
                print("message id not found")
            else:
                save_to_csv(cipher_obj)
                print(f"messages[{msg_id}] saved to csv.")
        elif choice==5:
            messages_log=load_from_csv()
            print("messages reloaded from csv.")
        elif choice==0:
            print("finish.")
            break
        else:
            print("invalid choice,please select a valid option.")
if __name__=="__main__":
    main()