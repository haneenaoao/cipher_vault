from classes import Base_cipher,Advanced_cipher
import csv
def save_to_csv(cipher,filename="cipher_data.csv"):
    cipher_type=cipher.cipher_type
    text=cipher.get_text()
    shift=cipher._shift
    if isinstance(cipher,Advanced_cipher):
        keyword=cipher._keyword
    else:
        keyword=None
    is_encrypted=cipher.is_encrypted
    try:
        with open(filename,"w",newline="",encoding="utf-8") as f:
            writer=csv.writer(f)
            writer.writerow(["cipher_type","text","shift","keyword","is_encrypted"])
            writer.writerow([cipher_type,text,shift,keyword,is_encrypted])
    except Exception as e :
        print(f"Error saving to csv ({filename}):{e}")
    