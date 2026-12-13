import sys
from pathlib import Path
import customtkinter as ctk
from customtkinter import filedialog


class LetterEditor(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Letter Editor")
        self.geometry("800x500")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.bind("<Control-s>", self.save_button_func)

        self.top_bar = ctk.CTkFrame(self)

        self.theme_chooser = ctk.CTkSegmentedButton(self.top_bar, values=["Dark", "Light"], command=lambda value: ctk.set_appearance_mode(value))
        self.theme_chooser.set(ctk.get_appearance_mode())
        self.theme_chooser.pack(side="left", padx=5, pady=5)

        self.save_button = ctk.CTkButton(self.top_bar, text="Save", width=100, command=self.save_button_func)
        self.save_button.pack(side="right", padx=5, pady=5)

        self.close_button = ctk.CTkButton(self.top_bar, text="Close file", width=100, command=self.close_button_func)
        self.close_button.pack(side="right", padx=5, pady=5)

        self.open_button = ctk.CTkButton(self.top_bar, text="Open", width=100, command=self.open_button_func)
        self.open_button.pack(side="right", padx=5, pady=5)

        self.file_label = ctk.CTkLabel(self.top_bar, font=("Arial", 15))
        self.file_label.pack(padx=5, pady=5)

        self.top_bar.grid(column=0, row=0, sticky="ew", padx=10, pady=(10, 0))

        self.textbox = ctk.CTkTextbox(self, font=("Arial", 15))
        self.textbox.grid(column=0, row=1, sticky="nsew", padx=10, pady=10)

        if len(sys.argv) > 1:
            self.path = Path(sys.argv[1])
            if self.path and self.path.exists():
                self.textbox.insert("1.0", self.path.read_text(encoding="utf-8"))
                self.file_label.configure(text=self.path.name)
            else:
                self.path = None
                self.file_label.configure(text="")
        else:
            self.path = None
            self.file_label.configure(text="")

    def open_button_func(self):
        path = filedialog.askopenfilename(filetypes=[
            ("Letter File", "*.txt"),
            ("Letter File", "*.let"),
            ("Letter File", "*.letter"),
            ("All Files", "*.*")
        ])
        if path:
            self.path = Path(path)
            self.textbox.delete("1.0", "end-1c")
            self.textbox.insert("1.0", self.path.read_text(encoding="utf-8"))
            self.file_label.configure(text=self.path.name)

    def save_button_func(self, event=None):
        if self.path:
            self.path.write_text(self.textbox.get("1.0", "end-1c"), encoding="utf-8")
            self.file_label.configure(text=self.path.name + " ✔")
            self.after(1000, lambda: self.file_label.configure(text=self.path.name))
        else:
            name = ctk.CTkInputDialog(title="Save", text="Enter file name").get_input()
            if name:
                file = filedialog.asksaveasfilename(
                    initialfile=name,
                    defaultextension=".txt",
                    filetypes=[
                        ("Letter File", "*.txt"),
                        ("Letter File", "*.let"),
                        ("Letter File", "*.letter"),
                        ("All Files", "*.*")
                    ]
                )
                if file:
                    self.path = Path(file)
                    self.path.write_text(self.textbox.get("1.0", "end-1c"), encoding="utf-8")
                    self.file_label.configure(text=self.path.name)

    def close_button_func(self):
        self.textbox.delete("1.0", "end-1c")
        self.path = None
        self.file_label.configure(text="")


if __name__ == "__main__":
    editor = LetterEditor()
    editor.mainloop()
