import os
import pandas as pd
import tkinter as tk
from tkinter import filedialog

# Crear una ventana oculta de tkinter
root = tk.Tk()
root.withdraw()

# Abrir un cuadro de diálogo para seleccionar el archivo CSV
csv_path = filedialog.askopenfilename(title="Selecciona el archivo CSV", filetypes=[("CSV files", "*.csv")])

if csv_path:
    # Leer el archivo CSV
    data = pd.read_csv(csv_path)

    # Solicitar el nombre de la columna
    column_name = input("Introduce el nombre de la columna a extraer: ")

    # Verificar si la columna existe en el DataFrame
    if column_name in data.columns:
        # Extraer la columna especificada
        extracted_column = data[[column_name]]

        # Crear una carpeta con el mismo nombre del archivo CSV en la misma ruta
        csv_folder, csv_file = os.path.split(csv_path)
        csv_name, _ = os.path.splitext(csv_file)
        new_folder_path = os.path.join(csv_folder, csv_name)
        os.makedirs(new_folder_path, exist_ok=True)

        # Dividir la columna extraída en bloques de 320,000 filas como máximo
        max_rows = 210000
        num_files = -(-len(extracted_column) // max_rows)  # Calcular el número de archivos necesarios

        # Crear los archivos XLSX con solo la columna extraída dentro de la nueva carpeta
        for i in range(num_files):
            start_row = i * max_rows
            end_row = min((i + 1) * max_rows, len(extracted_column))
            xlsx_file = f"{i + 1}.xlsx"
            xlsx_path = os.path.join(new_folder_path, xlsx_file)
            extracted_column[start_row:end_row].to_excel(xlsx_path, index=False)
            print(f"Archivo {xlsx_path} creado con éxito.")
    else:
        print(f"La columna '{column_name}' no se encuentra en el archivo CSV.")
else:
    print("No se seleccionó ningún archivo CSV.")