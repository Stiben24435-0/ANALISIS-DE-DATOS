# 📊 Proyecto de Análisis de Ventas

Este proyecto realiza un **análisis de ventas diarias** usando **Python**, **Pandas**, **SQLite** y **Matplotlib**.  
El objetivo es generar estadísticas desde el producto más vendido hasta el menos vendido, mostrar ingresos totales y guardar los datos en una base de datos y en un archivo CSV.

---

## 🚀 Características

- Procesa datos de ventas diarias.
- Calcula:
  - 📦 Cantidad total vendida por producto.
  - 💰 Ingresos generados por producto.
- Guarda resultados en:
  - `ventas_diarias.csv`
  - `ventas.db` (SQLite)
- Genera un gráfico con las ventas por producto.

---

## 🛠️ Requisitos

- Python 3.9 o superior  
- Librerías necesarias (ver `requirements.txt`):
  - `pandas`
  - `matplotlib`

---

## 📥 Instalación

Clona este repositorio y entra a la carpeta:

```bash
git clone https://github.com/Stiben24435-0/ANALISIS-DE-DATOS.git
cd ANALISIS-DE-DATOS

python -m venv venv
source venv/Scripts/activate   # En Windows (Git Bash)
# o
venv\Scripts\activate          # En Windows CMD/PowerShell


```
# ejecuta

pip install -r requirements.txt


📊 Ejemplo de salida en consola
markdown
Copiar
Editar
📊 Estadísticas de Ventas:

          Cantidad_Total  Ingresos_Totales
Producto                                  
Manzanas              90             180.0
Peras                 50             150.0
Plátanos              40              72.0
Naranjas              25              62.5
