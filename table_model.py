class TableModel:
    def __init__(self, title, headers, rows=None):
        self.title = str(title).strip()
        self.headers = [str(h).strip() for h in headers]
        if rows is None:
            rows = []
        self.rows = [self._fix_row(r) for r in rows]
        self.shown_rows = [list(r) for r in self.rows]
        self.sort_col = None
        self.sort_desc = False

    def _fix_row(self, row):
        n = len(self.headers)
        res = [str(x).strip() for x in row[:n]]
        while len(res) < n:
            res.append("")
        return res

    def filter_rows(self, text):
        q = text.strip().lower()
        if q == "":
            self.shown_rows = [list(r) for r in self.rows]
        else:
            self.shown_rows = []
            for row in self.rows:
                found = False
                for cell in row:
                    if q in cell.lower():
                        found = True
                        break
                if found:
                    self.shown_rows.append(list(row))

        if self.sort_col is not None:
            self.sort_by_column(self.sort_col, desc=self.sort_desc, toggle=False)

    def _sort_key(self, val):
        s = val.replace(",", ".").replace(" ", "").strip()
        if s == "":
            return (2, "")
        try:
            return (0, float(s))
        except ValueError:
            return (1, val.lower())

    def sort_by_column(self, col_idx, desc=None, toggle=True):
        if col_idx < 0 or col_idx >= len(self.headers):
            return

        if desc is not None:
            self.sort_desc = desc
        elif toggle and self.sort_col == col_idx:
            self.sort_desc = not self.sort_desc
        else:
            self.sort_desc = False

        self.sort_col = col_idx
        self.shown_rows.sort(
            key=lambda r: self._sort_key(r[col_idx]),
            reverse=self.sort_desc,
        )