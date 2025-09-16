from tkinter import*
from random import choice
import string

class App:
    def __init__(self):
        self.window = Tk()
        self.window.title('password_generator')
        try:
            self.window.iconbitmap('logo.ico')
            self.window.iconphoto(False, PhotoImage(file='logo.png'))
        except Exception:
            # If icon files are missing or unsupported on the platform, continue without failing
            pass
        self.window.geometry('500x255')
        self.window.config(bg='gray')

        #component creation
        self.label()
        self.entry()
        self.button()

    def label(self):
        label_title = Label(self.window, text='Welcome to password generator', font=('Courier', 20), bg='gray', fg='black')
        label_title.pack()

    def entry(self):
        # Length control
        length_frame = Frame(self.window, bg='gray')
        length_frame.pack(pady=10)

        length_label = Label(length_frame, text='Length:', font=('Courier', 12), bg='gray', fg='black')
        length_label.pack(side=LEFT, padx=(0, 8))

        self.length_var = StringVar(value='28')
        self.length_entry = Entry(length_frame, textvariable=self.length_var, font=('Courier', 12), width=6, bg='white', fg='black', relief='solid')
        self.length_entry.pack(side=LEFT)

        # Password display entry
        self.password_entry = Entry(self.window, font=('Courier', 20), bg='white', fg='black', width=30, relief='solid')
        self.password_entry.pack(pady=20)

    def button(self):
        buttons_frame = Frame(self.window, bg='gray')
        buttons_frame.pack()

        generate_btn = Button(buttons_frame, text="Generate Password", font=('Courier', 12), bg='white', fg='black', width=18, command=self.generate_password)
        generate_btn.pack(side=LEFT, padx=6)

        copy_btn = Button(buttons_frame, text="Copy", font=('Courier', 12), bg='white', fg='black', width=8, command=self.copy_password)
        copy_btn.pack(side=LEFT, padx=6)

    def generate_password(self):
        # Determine desired length (fallback to 28 on invalid input)
        try:
            length = int(self.length_var.get())
            if length <= 0:
                length = 28
        except Exception:
            length = 28

        characters = string.ascii_letters + string.punctuation + string.digits
        password = "".join(choice(characters) for _ in range(length))

        self.password_entry.delete(0, END)
        self.password_entry.insert(0, password)

    def copy_password(self):
        # Copy current password to the clipboard
        current = self.password_entry.get()
        if current:
            self.window.clipboard_clear()
            self.window.clipboard_append(current)
        
#display
app = App()
app.window.mainloop()