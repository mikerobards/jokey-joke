import tkinter as tk
from tkinter import scrolledtext, messagebox
import pyjokes

class JokeGenerator:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        self.root.title("Jokey Joke Generator")
        self.root.geometry("600x400")
        self.root.resizable(True, True)
        
    def create_widgets(self):
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_label = tk.Label(
            main_frame, 
            text="🤣 Joke Generator 🤣", 
            font=("Arial", 18, "bold"),
            fg="#2E86AB"
        )
        title_label.pack(pady=(0, 20))
        
        self.joke_text = scrolledtext.ScrolledText(
            main_frame,
            wrap=tk.WORD,
            width=60,
            height=10,
            font=("Georgia", 14),
            bg="#F8F9FA",
            fg="#2C3E50",
            relief=tk.SUNKEN,
            borderwidth=2,
            padx=10,
            pady=10
        )
        self.joke_text.pack(pady=(0, 20), fill=tk.BOTH, expand=True)
        
        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=(0, 10))
        
        self.get_joke_btn = tk.Button(
            button_frame,
            text="🎭 Get New Joke",
            command=self.get_new_joke,
            font=("Arial", 14, "bold"),
            bg="#E8F6FF",
            fg="#2563EB",
            relief=tk.RAISED,
            borderwidth=2,
            padx=25,
            pady=12,
            cursor="hand2",
            activebackground="#DBEAFE",
            activeforeground="#1D4ED8",
            highlightthickness=0
        )
        self.get_joke_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_btn = tk.Button(
            button_frame,
            text="🗑️ Clear",
            command=self.clear_joke,
            font=("Arial", 14),
            bg="#FEF2F2",
            fg="#DC2626",
            relief=tk.RAISED,
            borderwidth=2,
            padx=25,
            pady=12,
            cursor="hand2",
            activebackground="#FEE2E2",
            activeforeground="#B91C1C",
            highlightthickness=0
        )
        self.clear_btn.pack(side=tk.LEFT)
        
        self.display_welcome_message()
        
    def get_new_joke(self):
        try:
            joke = pyjokes.get_joke()
            self.display_joke(joke)
        except Exception as e:
            messagebox.showerror("Error", f"Could not fetch joke: {str(e)}")
            
    def display_joke(self, joke):
        self.joke_text.delete(1.0, tk.END)
        self.joke_text.insert(tk.END, joke)
        
    def clear_joke(self):
        self.joke_text.delete(1.0, tk.END)
        self.display_welcome_message()
        
    def display_welcome_message(self):
        welcome_msg = "Welcome to the Joke Generator!\n\nClick 'Get New Joke' to start laughing! 😄"
        self.joke_text.insert(tk.END, welcome_msg)

def main():
    root = tk.Tk()
    JokeGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()