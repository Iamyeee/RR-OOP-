import tkinter as tk
from tkinter import ttk


class TableView(ttk.Frame):
    def __init__(self, parent, on_column_click=None):
        super().__init__(parent)
        self.on_column_click = on_column_click
        self._make_ui()

    def _make_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        self.tree = ttk.Treeview(self, show="headings", selectmode="browse")
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)

        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        self.tree.tag_configure("even", background="#FFFFFF")
        self.tree.tag_configure("odd", background="#F4F6F9")

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

    def render(self, headers, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)

        cols = [f"c{i}" for i in range(len(headers))]
        self.tree["columns"] = cols

        for i, col_id in enumerate(cols):
            title = headers[i]
            w = max(110, min(280, len(title) * 11 + 36))
            self.tree.heading(
                col_id,
                text=title,
                command=lambda idx=i: self._on_header(idx),
            )
            self.tree.column(col_id, width=w, minwidth=80, anchor="w")

        for r_idx, row in enumerate(rows):
            tag = "even" if r_idx % 2 == 0 else "odd"
            self.tree.insert("", tk.END, values=row, tags=(tag,))

    def _on_header(self, col_idx):
        if self.on_column_click is not None:
            self.on_column_click(col_idx)