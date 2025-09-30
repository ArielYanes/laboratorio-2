# ============================
# Laboratorio 2: Análisis de Datos con Pandas
# Integrantes:Marielena Velasquez Escobar
#             Ariel Esau Yanes Quintanilla
# Fecha: [30/09/2025]
# ============================

# Primero importamos las librerías necesarias
import pandas as pd  # Para trabajar con tablas (DataFrames)
import numpy as np   # Para hacer cálculos numéricos

# ============================
# 1. Cargar el dataset
# ============================
# Aquí leo el archivo CSV con los datos de laptops
# Asegúrate de poner la ruta correcta en tu computadora
df = pd.read_csv(r"C:\Users\ASUS\Downloads\archive\laptops.csv")

# ============================
# 2. Resumen estadístico del dataset
# ============================
# Uso describe() para ver un resumen general de los datos
# Esto incluye conteo de filas, valores únicos, promedio, etc.
# include="all" sirve para incluir también las columnas que no son números
print("=== Resumen estadístico del dataset ===")
print(df.describe(include="all"))

# ============================
# 3. Tipos de datos
# ============================
# Revisamos el tipo de cada columna con dtypes
# Esto ayuda a saber qué tipo de análisis se puede hacer en cada columna
print("\n=== Tipos de datos por columna ===")
print(df.dtypes)

# ============================
# 4. Primeros y últimos registros
# ============================
# Uso head() para ver las primeras filas y detectar si los datos se ven correctos
# Uso tail() para ver las últimas filas y buscar tendencias o errores
print("\n=== Primeros registros (head) ===")
print(df.head())

print("\n=== Últimos registros (tail) ===")
print(df.tail())

# ============================
# 5. Limpiar la columna 'price'
# ============================
# La columna 'price' viene con símbolos y comas, entonces primero los quitamos
# Luego convierto todo a números para poder hacer cálculos estadísticos
df["price_clean"] = (
    df["price"]
    .str.replace("₹", "", regex=False)  # Quitar símbolo de rupia
    .str.replace(",", "", regex=False)  # Quitar comas
    .str.strip()                         # Quitar espacios al inicio o final
)

# Convertimos a número. Si hay algún error se pone NaN
df["price_clean"] = pd.to_numeric(df["price_clean"], errors="coerce")

# ============================
# 6. Ordenar por precio
# ============================
# Ahora puedo ver cuáles laptops son más baratas y cuáles más caras
print("\n=== Ordenar por precio (menor a mayor) ===")
print(df.sort_values(by="price_clean").head(10))  # Las 10 más baratas

print("\n=== Ordenar por precio (mayor a menor) ===")
print(df.sort_values(by="price_clean", ascending=False).head(10))  # Las 10 más caras

# ============================
# 7. Medidas estadísticas sobre 'price_clean'
# ============================
# Aquí calculo la media, mediana y desviación estándar
# La media nos dice el promedio, la mediana el valor del medio
# y la desviación estándar nos muestra qué tan dispersos están los precios
print("\n=== Medidas estadísticas sobre columna 'price_clean' ===")
print(f"Media: {df['price_clean'].mean():.2f}")        # Promedio de precios
print(f"Mediana: {df['price_clean'].median():.2f}")    # Valor central
print(f"Desviación estándar: {df['price_clean'].std():.2f}")  # Variabilidad de los precios


