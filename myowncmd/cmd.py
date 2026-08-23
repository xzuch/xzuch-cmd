import tkinter as tk
import subprocess, shlex, threading

class ShellGUI():
    def __init__(self, root):
        self.output = tk.Text(root, bg="#1c12a3", fg="white")
        self.output.pack(fill="both", expand=True)

        self.entry = tk.Entry(root, bg="black", fg="white")
        self.entry.pack(fill="x")
        self.entry.bind("<Return>", self.run_command)
        self.entry.focus()

    def run_command(self, event):
        cmd = self.entry.get()
        self.entry.delete(0, tk.END)
        self.output.insert(tk.END, f"{cmd}\n")

        threading.Thread(target=self.execute, args=(cmd,)).start()

    def execute(self, cmd):
        try:
            result = subprocess.run(shlex.split(cmd), capture_output=True, text=True)
            self.output.insert(tk.END, result.stdout + result.stderr)
        except Exception as e:
            self.output.insert(tk.END, str(e), + "\n")

def main():
    # функции: repl-цикл, parse_tokens, form_command, check_builtins
    # либы: subprocess, os, sys, shlex, tkinter
    root = tk.Tk()
    root.title("xzuch cmd")
    root.geometry("800x500")
    app=ShellGUI(root)
    print("Командная строка запущена.")
    root.mainloop()
if __name__ == "__main__":
    main()