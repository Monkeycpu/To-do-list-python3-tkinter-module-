import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title('To-Do List App')
        self.root.geometry("400x300")
        self.create_widgets()
    
    def create_widgets(self):
        # Frame for task entry and add button
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)
        
        # Entry widget for new task input
        self.task_entry = tk.Entry(input_frame, width=40)
        self.task_entry.pack(side=tk.LEFT, padx=(0, 10))
        self.task_entry.focus()  # Set focus to the entry field
        
        # Button to add a new task
        add_button = tk.Button(input_frame, text="Add Task", command=self.add_task)
        add_button.pack(side=tk.LEFT)
        
        # Frame for the listbox and scrollbar
        list_frame = tk.Frame(self.root)
        list_frame.pack(pady=10)
        
        self.listbox = tk.Listbox(list_frame, width=50, height=10)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH)
        
        scrollbar = tk.Scrollbar(list_frame, orient="vertical")
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Configure the listbox to work with the scrollbar
        self.listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)
        
        # Button to delete the selected task
        delete_button = tk.Button(self.root, text="Delete Selected", command=self.delete_task)
        delete_button.pack(pady=10)
    
    def add_task(self):
        # Grab the task entered, strip unnecessary whitespace
        task = self.task_entry.get().strip()
        if task:
            self.listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task")
    
    def delete_task(self):
        try:
            # Get the index of the selected task and remove it
            selected_index = self.listbox.curselection()[0]
            self.listbox.delete(selected_index)
        except IndexError:
            messagebox.showwarning("Selection Error", "Please select a task to delete")

def main():
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
