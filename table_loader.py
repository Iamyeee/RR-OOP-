import csv
import os
from table_model import TableModel


class TableLoadError(Exception):
    pass


class CsvTableLoader:
    def __init__(self):
        self.encodings = ["utf-8-sig", "utf-8", "cp1251"]

    def load(self, file_path):
        if not os.path.isfile(file_path):
            raise TableLoadError("Файл не знайдено.")

        text = self._read_file(file_path)
        if text.strip() == "":
            raise TableLoadError("Файл порожній.")

        sep = self._get_sep(text)
        reader = csv.reader(text.splitlines(), delimiter=sep)
        lines = [row for row in reader if any(cell.strip() for cell in row)]

        if len(lines) == 0:
            raise TableLoadError("У файлі немає даних.")

        headers = lines[0]
        rows = lines[1:]
        if all(h.strip() == "" for h in headers):
            raise TableLoadError("Не вдалося прочитати заголовки стовпців.")

        title = os.path.splitext(os.path.basename(file_path))[0]
        return TableModel(title, headers, rows)

    def _read_file(self, file_path):
        for enc in self.encodings:
            try:
                with open(file_path, "r", encoding=enc) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        raise TableLoadError("Невідоме кодування файлу.")

    def _get_sep(self, text):
        first = text.splitlines()[0] if text.splitlines() else ""
        if first.count(";") > first.count(","):
            return ";"
        if first.count("\t") > first.count(","):
            return "\t"
        return ","

    def get_sample_tables(self):
        t1 = TableModel(
            "Успішність студентів групи",
            ["№", "ПІБ", "Група", "ООП", "Середній бал"],
            [
                ["1", "Коваленко А.В.", "КН-23", "92", "88.5"],
                ["2", "Мельник І.О.", "КН-23", "78", "81.0"],
                ["3", "Шевченко М.П.", "КН-23", "96", "94.2"],
                ["4", "Бондар Д.С.", "КН-23", "65", "72.4"],
                ["5", "Ткаченко О.Р.", "КН-23", "85", "86.1"],
            ],
        )

        t2 = TableModel(
            "Комплектуючі та ціни",
            ["Код", "Назва", "Категорія", "Кількість", "Ціна, грн"],
            [
                ["101", "SSD NVMe 1TB", "Накопичувачі", "14", "3450"],
                ["102", "DDR5 32GB Kit", "Пам'ять", "8", "5200"],
                ["103", "Монітор 27\" IPS", "Монітори", "5", "11800"],
                ["104", "Механічна клавіатура", "Периферія", "22", "2890"],
                ["105", "Блок живлення 750W", "Живлення", "11", "4100"],
            ],
        )

        return {
            t1.title: t1,
            t2.title: t2,
        }