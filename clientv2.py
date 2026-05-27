import socket
import threading
import tkinter
import tkinter.scrolledtext
from tkinter import simpledialog

HOST = "127.0.0.1"
PORT = 9090


class Client:

    def __init__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.running = True
        self.gui_done = False

        # Nickname girişi
        root = tkinter.Tk()
        root.withdraw()
        self.nickname = simpledialog.askstring(
            "Nickname", "Choose nickname:", parent=root
        )
        root.destroy()

        if not self.nickname:
            self.nickname = "Anonymous"

        try:
            self.sock.connect((HOST, PORT))
        except Exception as e:
            print(f"Server'a bağlanılamadı: {e}")
            return

        # Doğrudan ana thread üzerinde başlatıyoruz
        self.gui_loop()

    def gui_loop(self):
        self.win = tkinter.Tk()
        self.win.title("Chat")

        self.text_area = tkinter.scrolledtext.ScrolledText(self.win)
        self.text_area.pack(padx=20, pady=20)
        self.text_area.config(state="disabled")

        self.input_area = tkinter.Text(self.win, height=3)
        self.input_area.pack(padx=20, pady=20)
        self.input_area.bind("<Return>", self.shortcut_write)

        self.send_button = tkinter.Button(
            self.win, text="Send", command=self.write
        )
        self.send_button.pack(pady=10)

        self.gui_done = True

        # Ağ dinleme thread'i arayüz bittikten SONRA başlıyor
        receive_thread = threading.Thread(target=self.receive)
        receive_thread.daemon = True
        receive_thread.start()

        self.win.protocol("WM_DELETE_WINDOW", self.stop)
        self.win.mainloop()

    def write(self):
        message = self.input_area.get("1.0", "end").strip()
        if message:
            final_message = f"{self.nickname}: {message}"
            try:
                self.sock.send(final_message.encode("utf-8"))
            except Exception:
                self.stop()
        self.input_area.delete("1.0", "end")

    def shortcut_write(self, event):
        self.write()
        return "break"

    def display_message(self, message):
        if not self.gui_done:
            return
        self.text_area.config(state="normal")
        self.text_area.insert("end", message + "\n")
        self.text_area.yview("end")
        self.text_area.config(state="disabled")

    def receive(self):
        while self.running:
            try:
                message = self.sock.recv(1024).decode("utf-8")
                if message == "NICK":
                    self.sock.send(self.nickname.encode("utf-8"))
                else:
                    self.win.after(0, self.display_message, message)
            except Exception:
                self.stop()
                break

    def stop(self):
        if not self.running:
            return
        self.running = False
        self.gui_done = False
        try:
            self.sock.close()
        except:
            pass
        try:
            self.win.destroy()
        except:
            pass


if __name__ == "__main__":
    client = Client()