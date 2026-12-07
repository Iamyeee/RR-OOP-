import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from table_loader import CsvTableLoader, TableLoadError
from table_model import TableModel
from table_view import TableView


class TableViewerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Програма показу таблиць — Варіант №3")
        self.root.geometry("860x500")
        self.root.minsize(640, 360)

        self.loader = CsvTableLoader()
        self.samples = self.loader.get_sample_tables()
        first_name = list(self.samples.keys())[0]
        self.model = self.samples[first_name]

        self.search_var = tk.StringVar()
        self.preset_var = tk.StringVar(value=first_name)
        self.status_var = tk.StringVar()

        self._make_ui()
        self._update_ui()

    def _make_ui(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)

        top = ttk.Frame(frame)
        top.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        top.columnconfigure(4, weight=1)

        ttk.Button(top, text="Відкрити CSV...", command=self._open_csv).grid(
            row=0, column=0, padx=(0, 8)
        )

        ttk.Label(top, text="Приклад:").grid(row=0, column=1, padx=(0, 4))
        combo = ttk.Combobox(
            top,
            textvariable=self.preset_var,
            values=list(self.samples.keys()),
            state="readonly",
            width=26,
        )
        combo.grid(row=0, column=2, padx=(0, 12))
        combo.bind("<<ComboboxSelected>>", self._on_preset)

        ttk.Label(top, text="Пошук:").grid(row=0, column=3, padx=(0, 4))
        entry = ttk.Entry(top, textvariable=self.search_var)
        entry.grid(row=0, column=4, sticky="ew", padx=(0, 6))
        entry.bind("<KeyRelease>", self._on_search)

        ttk.Button(top, text="Скинути", command=self._reset).grid(row=0, column=5)

        self.view = TableView(frame, on_column_click=self._on_sort)
        self.view.grid(row=1, column=0, sticky="nsew")

        status = ttk.Label(frame, textvariable=self.status_var, anchor="w", padding=(2, 6, 2, 0))
        status.grid(row=2, column=0, sticky="ew")

    def _open_csv(self):
        path = filedialog.askopenfilename(
            title="Оберіть CSV-файл",
            filetypes=[("CSV файли", "*.csv"), ("Текстові файли", "*.txt"), ("Усі файли", "*.*")],
        )
        if not path:
            return

        try:
            new_model = self.loader.load(path)
        except TableLoadError as err:
            messagebox.showerror("Помилка", str(err))
            return

        self.model = new_model
        self.preset_var.set("")
        self.search_var.set("")
        self._update_ui()

    def _on_preset(self, event):
        name = self.preset_var.get()
        sample = self.samples.get(name)
        if sample is not None:
            self.model = TableModel(
                sample.title,
                list(sample.headers),
                [list(r) for r in sample.rows],
            )
            self.search_var.set("")
            self._update_ui()

    def _on_search(self, event=None):
        self.model.filter_rows(self.search_var.get())
        self._update_ui()

    def _reset(self):
        self.search_var.set("")
        self.model.filter_rows("")
        self._update_ui()

    def _on_sort(self, col_idx):
        self.model.sort_by_column(col_idx)
        self._update_ui()

    def _update_ui(self):
        self.view.render(self.model.headers, self.model.shown_rows)
        self.root.title(f"Програма показу таблиць — {self.model.title}")
        self.status_var.set(
            f"Таблиця: {self.model.title} | Показано рядків: {self.model.shown_rows.__len__()} з {len(self.model.rows)} | Стовпців: {len(self.model.headers)}"
        )


def main():
    root = tk.Tk()
    TableViewerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()