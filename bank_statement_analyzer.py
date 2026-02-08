import os
import re
import zipfile
import rarfile
import patool
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class BankStatementAnalyzer:
    def __init__(self, master):
        self.master = master
        self.master.title("Bank Statement Analyzer")
        self.create_widgets()

    def create_widgets(self):
        self.select_folder_btn = tk.Button(self.master, text="Select Folder", command=self.select_folder)
        self.select_folder_btn.pack(pady=10)

        self.tab_control = ttk.Notebook(self.master)
        self.tab_control.pack(expand=1, fill="both")

        self.summary_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.summary_tab, text='Summary')

        self.file_structure_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.file_structure_tab, text='File Structure')

        self.grouping_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.grouping_tab, text='Grouping')

    def select_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.analyze_folder(folder_selected)

    def analyze_folder(self, folder):
        for dirpath, _, filenames in os.walk(folder):
            for filename in filenames:
                if filename.endswith(('.zip', '.rar', '.7z')):
                    self.extract_archive(os.path.join(dirpath, filename))
                else:
                    bank_data = self.detect_bank_statements(os.path.join(dirpath, filename))
                    if bank_data:
                        self.group_bank_statements(bank_data)

    def extract_archive(self, filepath):
        if filepath.endswith('.zip'): 
            with zipfile.ZipFile(filepath, 'r') as zip_ref:
                zip_ref.extractall(os.path.dirname(filepath))
        elif filepath.endswith('.rar'):
            with rarfile.RarFile(filepath) as rar_ref:
                rar_ref.extractall(os.path.dirname(filepath))
        elif filepath.endswith('.7z'):
            patool.extract(filepath, outdir=os.path.dirname(filepath))

    def detect_bank_statements(self, filepath):
        patterns = {
            'ALFA': r'Alfa Bank',
            'VTB': r'VTB Bank',
            'PSB': r'PSB Bank',
            'ROSBANK': r'Rosbank',
            'SBERBANK': r'Sberbank',
            'SOVCOMBANK': r'Sovcombank',
            'RSHB': r'RSHB'
        }
        with open(filepath, 'r') as file:
            content = file.read()
            detected_banks = {bank: re.findall(pattern, content) for bank, pattern in patterns.items() if re.findall(pattern, content)}
            return detected_banks

    def group_bank_statements(self, bank_data):
        # Logic to group statements by bank and update GUI
        pass

if __name__ == "__main__":
    root = tk.Tk()
    app = BankStatementAnalyzer(root)
    root.mainloop()