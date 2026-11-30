import tkinter as tk
import requests
import json

def get_data():
    username = entry.get().strip()

    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    data = response.json()

    result = {
        'company': data.get('company'),
        'created_at': data.get('created_at'),
        'email': data.get('email'),
        'id': data.get('id'),
        'name': data.get('name'),
        'url': data.get('url')
    }

    with open('result.json', 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, json.dumps(result, indent=4, ensure_ascii=False))

root = tk.Tk()
root.title("GitHub")
root.geometry("400x350")

tk.Label(root, text="Имя:").pack(pady=5)
entry = tk.Entry(root, width=30)
entry.pack()

tk.Button(root, text="Получить", command=get_data).pack(pady=5)

text_output = tk.Text(root, width=45, height=15)
text_output.pack()

root.mainloop()