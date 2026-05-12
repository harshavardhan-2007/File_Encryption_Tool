from cryptography.fernet import Fernet
key=Fernet.generate_key()
with open("Secert.key","wb") as key_file:
    key_file.write(key)
cipher=Fernet(key)
with open("sample.txt","rb") as file:
    data =file.read()
encrypted_data=cipher.encrypt(data)
with open("sample.txt","wb") as file:
    file.write(encrypted_data)
print("File Encrypted Successfully !")