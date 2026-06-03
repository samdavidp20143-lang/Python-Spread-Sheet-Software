import tkinter as tk
from tkinter import filedialog
import csv

class Spreadsheet:
    def __init__(self, root):
        self.root = root
        self.root.title("SamSheet")
        self.rows = 30
        self.cols = 15

        self.cells = {}

        frame = tk.Frame(root)
        frame.pack(fill="both", expand=True)

        # Scrollbars
        canvas = tk.Canvas(frame)
        scrollbar_y = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollbar_x = tk.Scrollbar(frame, orient="horizontal", command=canvas.xview)

        self.sheet = tk.Frame(canvas)

        self.sheet.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.sheet, anchor="nw")

        canvas.configure(yscrollcommand=scrollbar_y.set)
        canvas.configure(xscrollcommand=scrollbar_x.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")

        # Create headers
        for c in range(self.cols):
            label = tk.Label(self.sheet, text=chr(65+c), bg="lightgray", width=12)
            label.grid(row=0, column=c+1)

        for r in range(self.rows):
            label = tk.Label(self.sheet, text=str(r+1), bg="lightgray", width=5)
            label.grid(row=r+1, column=0)

        # Create cells
        for r in range(self.rows):
            for c in range(self.cols):
                e = tk.Entry(self.sheet, width=12)
                e.grid(row=r+1, column=c+1)
                e.bind("<FocusOut>", self.update_cell)
                self.cells[(r, c)] = e

        # Menu
        menu = tk.Menu(root)
        root.config(menu=menu)

        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open CSV", command=self.open_csv)
        file_menu.add_command(label="Save CSV", command=self.save_csv)

    def cell_name(self, r, c):
        return f"{chr(65+c)}{r+1}"

    def get_value(self, text):
        if text.startswith("="):
            try:
                expr = text[1:]
                for (r, c), cell in self.cells.items():
                    name = self.cell_name(r, c)
                    expr = expr.replace(name, cell.get())
                return str(eval(expr))
            except:
                return "ERR"
        return text

    def update_cell(self, event):
        for (r, c), cell in self.cells.items():
            val = cell.get()
            result = self.get_value(val)
            if val.startswith("="):
                cell.delete(0, tk.END)
                cell.insert(0, result)

    def save_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv")
        if path:
            with open(path, "w", newline="") as f:
                writer = csv.writer(f)
                for r in range(self.rows):
                    row = [self.cells[(r, c)].get() for c in range(self.cols)]
                    writer.writerow(row)

    def open_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if path:
            with open(path, "r") as f:
                reader = csv.reader(f)
                for r, row in enumerate(reader):
                    for c, val in enumerate(row):
                        if (r, c) in self.cells:
                            self.cells[(r, c)].delete(0, tk.END)
                            self.cells[(r, c)].insert(0, val)

# Run app
root = tk.Tk()
app = Spreadsheet(root)
root.mainloop()
