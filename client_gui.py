import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, simpledialog

HOST = '127.0.0.1'
PORT = 5000

nickname = None
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == "NICK":
                client.send(nickname.encode('utf-8'))
            else:
                chat_area.config(state=tk.NORMAL)
                chat_area.insert(tk.END, message + "\n")
                chat_area.config(state=tk.DISABLED)
                chat_area.yview(tk.END)
        except:
            print("Disconnected from server")
            client.close()
            break

def write():
    message = f"{nickname}: {input_box.get()}"
    client.send(message.encode('utf-8'))
    input_box.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Chat Application")

chat_area = scrolledtext.ScrolledText(root)
chat_area.pack(padx=20, pady=5)
chat_area.config(state=tk.DISABLED)

input_box = tk.Entry(root, width=50)
input_box.pack(padx=20, pady=5)

send_button = tk.Button(root, text="Send", command=write)
send_button.pack()

nickname = simpledialog.askstring("Nickname", "Choose a nickname", parent=root)

receive_thread = threading.Thread(target=receive)
receive_thread.start()

root.mainloop()
