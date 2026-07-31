import string

s=input().lower()

print(set(string.ascii_lowercase)<=set(s))