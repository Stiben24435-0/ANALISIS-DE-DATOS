import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import os
from data import data
# Crear DataFrame
df = pd.DataFrame(data)

# Calcular total de venta
df["Total_Venta"] = df["Cantidad"] * df["Precio_Unitario"]

# Rutas de salida (en la carpeta actual)
csv_path = os.path.join(os.getcwd(), "ventas_diarias.csv")
db_path = os.path.join(os.getcwd(), "ventas.db")

# Guardar CSV
df.to_csv(csv_path, index=False)

# Crear base de datos SQLite
conn = sqlite3.connect(db_path)
df.to_sql("ventas", conn, if_exists="replace", index=False)

# Calcular estadísticas
estadisticas = df.groupby("Producto").agg(
    Cantidad_Total=("Cantidad", "sum"),
    Ingresos_Totales=("Total_Venta", "sum")
).sort_values(by="Ingresos_Totales", ascending=False)

print("📊 Estadísticas de Ventas:\n")
print(estadisticas)

# Graficar
plt.figure(figsize=(8,5))
plt.bar(estadisticas.index, estadisticas["Ingresos_Totales"])
plt.xlabel("Producto")
plt.ylabel("Ingresos Totales")
plt.title("Ventas por Producto (de mayor a menor)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
