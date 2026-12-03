from pwdlib import PasswordHash

hasher = PasswordHash.recommended()

password = "Manikandan@123"

hashed = hasher.hash(password)

print(hashed)

parts = hashed.split("$")

print("Algorithm:", parts[1])
print("Version:", parts[2])
print("Parameters:", parts[3])
print("Salt:", parts[4])
print("Hash:", parts[5])


verify_hash = hasher.verify(password+"3", hashed)
print(verify_hash)
