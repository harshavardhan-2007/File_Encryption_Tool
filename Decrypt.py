from cryptography.fernet import Fernet
with open("Secert.key","rb") as key_file:
    key=key_file.read()
cipher=Fernet(key)
with open("sample.txt","rb") as file:
    encrypted_data=file.read()
decrypted_data=cipher.decrypt(encrypted_data)
with open("sample.txt","wb") as file:
    file.write(decrypted_data)
print("Decrypted Successfully ! ")
