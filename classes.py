#  base class "Base-cipher" for shift_based message encryption,decryption,and frequency analysis.
class Base_cipher:
  def __init__(self,text,shift,cipher_type="Shift",is_encrypted=False):
    if not text or not str(text).strip():
      raise ValueError("Text can not be empty.")
    if not isinstance(shift,int) or isinstance(shift,bool):
      raise ValueError("Shift must be an integer.")
    self._text=str(text)
    self._shift=shift % 26
    self.cipher_type=cipher_type
    self.is_encrypted=is_encrypted
  def get_text(self):
    return self._text
  def encrypt(self):
    if self.is_encrypted:
      raise ValueError("Message is already encrypted.")
    result=""
    for ch in self._text:
      if ch.isupper():
        result+=chr(ord("A")+(ord(ch)-ord("A")+self._shift)%26)
      elif ch.islower():
        result+=chr(ord("a")+(ord(ch)-ord("a")+self._shift)%26)
      else:
        result+=ch
    self._text=result
    self.is_encrypted=True
    return self._text
  def decrypt(self):
    if not self.is_encrypted:
      raise ValueError("Message is not encrypted.")
    result=""
    for ch in self._text:
      if ch.isupper():
        result+=chr(ord("A")+(ord(ch)-ord("A")-self._shift)%26)
      elif ch.islower():
        result+=chr(ord("a")+(ord(ch)-ord("a")-self._shift)%26)
      else:
        result+=ch
    self._text=result
    self.is_encrypted=False
    return self._text
  def frequency_analysis(self):
    freq={}
    for ch in self._text:
      if ch.isalpha():
        ch=ch.lower()
        if ch in freq:
          freq[ch]+=1
        else:
          freq[ch]=1
    return dict(sorted(freq.items(),key=lambda item:item[1],reverse=True))
  def __str__(self):
    if self.is_encrypted:
      status="Encrypted"
    else:
      status="Decrypted"
    return f"cipher type:{self.cipher_type},shift:{self._shift},text:{self._text},status:{status}"
# Extended cipher class inheriting from Base_cipher to add advanced encryption features and extra utilities.
class Advanced_cipher(Base_cipher):
  def __init__(self,text,shift,cipher_type="Shift",is_encrypted=False,keyword="key"):
    super().__init__(text,shift,cipher_type=cipher_type,is_encrypted=is_encrypted)
    if not keyword or not str(keyword).strip():
      raise ValueError("keyword can not be empty ")
    self._keyword=keyword
  def encrypt(self):
    if self.is_encrypted:
        raise ValueError("Message is already encrypted.")
    clean_key=""
    for ch in self._keyword:
      if ch.isalpha():
        clean_key+=ch.lower()
    if not clean_key:
      raise ValueError("keyword doesn't  have vaild alphabetic")
    result=""
    key_index=0
    for ch in self._text:
      if ch.isupper():
        key_char=clean_key[key_index %len(clean_key)]
        key_shift=ord(key_char)-ord("a")
        result+=chr(ord("A")+(ord(ch)-ord("A")+key_shift)%26)
        key_index+=1
      elif ch.islower():
        key_char=clean_key[key_index %len(clean_key)]
        key_shift=ord(key_char)-ord("a")
        result+=chr(ord("a")+(ord(ch)-ord("a")+key_shift)%26)
        key_index+=1 
      else:
        result+=ch
    self._text=result
    self.is_encrypted=True
    return self._text
  def decrypt(self):
      if not self.is_encrypted:
        raise ValueError("Message is not encrypted.")
      clean_key=""
      for ch in self._keyword:
        if ch.isalpha():
            clean_key+=ch.lower()
      if not clean_key:
        raise ValueError("keyword doesn't  have vaild alphabetic")
      result=""
      key_index=0
      for ch in self._text:
        if ch.isupper():
            key_char=clean_key[key_index %len(clean_key)]
            key_shift=ord(key_char)-ord("a")
            result+=chr(ord("A")+(ord(ch)-ord("A")-key_shift)%26)
            key_index+=1
        elif ch.islower():
          key_char=clean_key[key_index %len(clean_key)]
          key_shift=ord(key_char)-ord("a")
          result+=chr(ord("a")+(ord(ch)-ord("a")-key_shift)%26)
          key_index+=1
        else:
          result+=ch
      self._text=result
      self.is_encrypted=False
      return self._text