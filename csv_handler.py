from classes import Base_cipher,Advanced_cipher
import csv
def _parse_keyword(raw_keyword):
    if raw_keyword is None:
        return None
    cleaned = raw_keyword.strip()
    if cleaned == "" or cleaned == "None":
        return None
    return cleaned
def _parse_bool(raw_value):
    if isinstance(raw_value, bool):
        return raw_value
    return str(raw_value).strip().lower() == "true"
def _build_cipher(cipher_type, text, shift, keyword, is_encrypted):
    if keyword is not None:
        cipher_obj = Advanced_cipher(text, shift, keyword)
    else:
        cipher_obj = Base_cipher(text, shift)
    cipher_obj.is_encrypted = is_encrypted
    return cipher_obj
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
def load_from_csv(filename="cipher_data.csv"):
    messages_log={}
    try:
        with open(filename,"r",newline="",encoding="utf-8") as f:
            read=csv.DictReader(f)
            for idx,row in enumerate(read,start=1):
                cipher_type=row["cipher_type"]
                text=row["text"]
                shift=int(row["shift"])
                keyword=_parse_keyword(row["keyword"])
                is_encrypted=_parse_bool(row["is_encrypted"])
                cipher_obj=_build_cipher(cipher_type,text,shift,keyword,is_encrypted)
                messages_log[idx]=cipher_obj
    except FileNotFoundError:
        print("The file not found")
    except Exception as e:
        print(f"Failed to load data from ({filename}):{e}")
    return  messages_log