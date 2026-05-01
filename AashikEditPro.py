import tkinter as tk # Main GUI library
from tkinter import filedialog, messagebox, simpledialog # Essential UI components

class AashikEditorPro:
    def __init__(self, root):
        self.root = root
        # Set the main window title for your project branding
        self.root.title("Aashik EDITOR PRO")
        self.root.geometry("1000x750")

        # Define the Dark Mode and Light Mode color schemes
        # Defaulting to Dark Mode (Carbon/Monokai style)
        self.dark_scheme = {
            "bg": "#1e1e1e",      # Deep charcoal background
            "fg": "#d4d4d4",      # Light grey text
            "insert": "#ffffff",  # White cursor
            "line_bg": "#252526", # Slightly lighter sidebar
            "line_fg": "#858585"  # Greyed out line numbers
        }

        self.light_scheme = {
            "bg": "#ffffff",      # Pure white background
            "fg": "#000000",      # Black text
            "insert": "#000000",  # Black cursor
            "line_bg": "#f0f0f0", # Light grey sidebar
            "line_fg": "#a0a0a0"  # Soft grey line numbers
        }

        # Create a main frame to organize the layout
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(expand=True, fill=tk.BOTH)

        # Create the Line Number column (on the left)
        self.line_numbers = tk.Text(
            self.main_frame, width=4, padx=5, takefocus=0, 
            border=0, font=("Consolas", 13), state='disabled'
        )
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

        # Create the Main Text Editor area
        self.text_area = tk.Text(
            self.main_frame, undo=True, wrap=tk.NONE, 
            font=("Consolas", 13), border=0
        )
        self.text_area.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)

        # Add a scrollbar that controls both text and line numbers
        self.scroll_y = tk.Scrollbar(self.main_frame, command=self.sync_scroll)
        self.text_area.configure(yscrollcommand=self.scroll_y.set)
        self.scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        # Status Bar at the very bottom
        self.status_bar = tk.Label(
            self.root, text="Mode: Dark | Lines: 1", 
            anchor=tk.W, relief=tk.SUNKEN, padx=10
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # Setup menus and keyboard events
        self.setup_menu()
        self.setup_events()
        
        # APPLY DARK MODE BY DEFAULT
        self.apply_theme(self.dark_scheme)

    def sync_scroll(self, *args):
        # Synchronize scrolling between text area and line numbers
        self.text_area.yview(*args)
        self.line_numbers.yview(*args)

    def setup_menu(self):
        # Initialize the top menu bar
        menu_bar = tk.Menu(self.root)
        self.root.config(menu=menu_bar)

        # File Menu operations
        file_m = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="File", menu=file_m)
        file_m.add_command(label="New", command=self.new_file)
        file_m.add_command(label="Open", command=self.open_file)
        file_m.add_command(label="Save", command=self.save_file)
        file_m.add_separator()
        file_m.add_command(label="Exit", command=self.root.quit)

        # Appearance Menu - This is where users toggle Dark/Light mode
        appearance_m = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Appearance", menu=appearance_m)
        appearance_m.add_command(label="Switch to Dark Mode", command=lambda: self.apply_theme(self.dark_scheme))
        appearance_m.add_command(label="Switch to Light Mode", command=lambda: self.apply_theme(self.light_scheme))

    def apply_theme(self, scheme):
        # Updates all UI components to match the selected color scheme
        self.text_area.config(
            bg=scheme["bg"], 
            fg=scheme["fg"], 
            insertbackground=scheme["insert"]
        )
        self.line_numbers.config(
            bg=scheme["line_bg"], 
            fg=scheme["line_fg"]
        )
        # Update status bar label based on the theme
        mode_name = "Dark" if scheme == self.dark_scheme else "Light"
        self.status_bar.config(text=f"Mode: {mode_name} | Lines: {self.get_line_count()}")

    def setup_events(self):
        # Listen for typing and scrolling to keep the UI updated
        self.text_area.bind('<KeyRelease>', self.on_content_change)
        self.text_area.bind('<MouseWheel>', self.update_line_numbers)

    def on_content_change(self, event=None):
        # Master function called whenever text changes
        self.update_line_numbers()
        self.update_status()

    def update_line_numbers(self):
        # Calculates and displays line counts on the left sidebar
        line_count = self.get_line_count()
        lines_string = "\n".join(str(i) for i in range(1, int(line_count) + 1))
        self.line_numbers.config(state='normal')
        self.line_numbers.delete(1.0, tk.END)
        self.line_numbers.insert(1.0, lines_string)
        self.line_numbers.config(state='disabled')

    def get_line_count(self):
        # Helper to get the total number of lines in the editor
        return self.text_area.index('end-1c').split('.')[0]

    def update_status(self):
        # Refreshes the information displayed in the bottom status bar
        mode = "Dark" if self.text_area.cget("bg") == "#1e1e1e" else "Light"
        self.status_bar.config(text=f"Mode: {mode} | Lines: {self.get_line_count()}")

    # --- Standard File Methods ---
    def new_file(self):
        self.text_area.delete(1.0, tk.END)
        self.update_line_numbers()

    def open_file(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, "r") as f:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, f.read())
            self.on_content_change()

    def save_file(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, "w") as f:
                f.write(self.text_area.get(1.0, tk.END))
            messagebox.showinfo("Success", "File Saved!")

if __name__ == "__main__":
    root = tk.Tk()
    # Initialize the Pro version of your editor
    app = AashikEditorPro(root)
    root.mainloop()

# MADE BY AASHIK PANDIT