import tkinter as tk
from tkinter import messagebox

class ToDoItem:
    def __init__(self, task_content):
        self.task_content = task_content
        self.next_item = None

class ToDoChain:
    def __init__(self):
        self.anchor_item = None
        self.tail_item = None

    def insert_item(self, task_content):
        fresh_item = ToDoItem(task_content)
        
        if self.anchor_item is None:
            self.anchor_item = fresh_item
            self.tail_item = fresh_item
        else:
            self.tail_item.next_item = fresh_item
            self.tail_item = fresh_item

class InteractiveFrontend:
    def __init__(self, main_window):
        self.task_chain = ToDoChain()
        
        self.main_window = main_window
        self.main_window.title("Gestor de Tareas Pendientes")
        self.main_window.geometry("450x500")
        self.main_window.config(bg="#2c3e50")

        self.title_label = tk.Label(
            self.main_window, 
            text="Mi Lista de Tareas", 
            font=("Helvetica", 18, "bold"), 
            bg="#2c3e50", 
            fg="#ecf0f1"
        )
        self.title_label.pack(pady=20)

        self.entry_box = tk.Entry(self.main_window, font=("Helvetica", 14), width=30)
        self.entry_box.pack(pady=10)

        self.submit_button = tk.Button(
            self.main_window, 
            text="Añadir a la lista", 
            bg="#27ae60", 
            fg="white", 
            font=("Helvetica", 12, "bold"), 
            command=self.process_new_task
        )
        self.submit_button.pack(pady=10)

        self.task_display = tk.Text(
            self.main_window, 
            height=12, 
            width=40, 
            font=("Helvetica", 12), 
            bg="#ecf0f1",
            state=tk.DISABLED
        )
        self.task_display.pack(pady=20)

    def process_new_task(self):
        user_input = self.entry_box.get()
        
        if user_input != "":
            self.task_chain.insert_item(user_input)
            self.entry_box.delete(0, tk.END)
            self.refresh_screen()
        else:
            messagebox.showwarning("Atención", "Escribe una tarea antes de intentar añadirla.")

    def refresh_screen(self):
        self.task_display.config(state=tk.NORMAL)
        self.task_display.delete("1.0", tk.END)

        pointer = self.task_chain.anchor_item
        sequence_number = 1

        while pointer is not None:
            task_line = str(sequence_number) + ". " + pointer.task_content + "\n"
            self.task_display.insert(tk.END, task_line)
            
            pointer = pointer.next_item
            sequence_number = sequence_number + 1

        self.task_display.config(state=tk.DISABLED)

if __name__ == "__main__":
    application_root = tk.Tk()
    app_instance = InteractiveFrontend(application_root)
    application_root.mainloop()