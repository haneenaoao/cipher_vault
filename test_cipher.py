from classes import Base_cipher, Advanced_cipher
from csv_handler import save_to_csv, load_from_csv
# 1. Base_cipher encrypt & decrypt
b = Base_cipher("hello", 3)
enc = b.encrypt()
assert enc=="khoor"
assert b.is_encrypted is True
assert b.decrypt() == "hello"
# 2. Advanced_cipher inheritance & decrypt
adv = Advanced_cipher("hello", 3, keyword="key")
assert isinstance(adv, Base_cipher)
adv_enc=adv.encrypt()
assert adv_enc !="hello"
assert adv_enc !=enc
assert adv.decrypt() == "hello"
# 3. Invalid operations raise ValueError
try:
    b.decrypt()
    assert False
except ValueError:
    pass
# 4. CSV save & load
save_to_csv(adv)
loaded = load_from_csv()
assert len(loaded) >= 1
print("All tests passed!")