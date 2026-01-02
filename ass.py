from queue import Queue
from datetime import datetime, timedelta

def get_words(wordlist_path):
    with open(wordlist_path, 'r', encoding='utf-8') as f:
        raw_words = f.read()
    words = Queue()
    for word in raw_words.split():
        words.put(word)
    return words

def generate_usernames(base="b22dcat", start="100", end="110", output_file="usernames.txt"):
    try:
        start_num = int(start.lstrip('0') or '0')
        end_num = int(end.lstrip('0') or '0')
    except ValueError:
        raise ValueError("Số bắt đầu và kết thúc phải là số hợp lệ")
    
    if start_num >= end_num:
        raise ValueError("Số bắt đầu phải nhỏ hơn số kết thúc")
    
    usernames = []
    for i in range(start_num, end_num + 1):
        formatted_num = f"{i:03d}"  
        usernames.append(f"{base}{formatted_num}")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for username in usernames:
            f.write(username + '\n')
    
    return output_file

def generate_passwords(start_year=2002, end_year=2004, output_file="passwords.txt"):
   
    passwords = []
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year + 1, 1, 1)  
    current_date = start_date
    
    while current_date < end_date:
        password = current_date.strftime("%d%m%Y")  
        passwords.append(password)
        current_date += timedelta(days=1)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for password in passwords:
            f.write(password + '\n')
    
    return output_file