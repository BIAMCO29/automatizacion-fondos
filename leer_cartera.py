"""Lección 0: leer una cartera desde Excel y resumirla."""
import pandas as pd

# 1. Leer el archivo Excel (debe estar en la misma carpeta)
cartera = pd.read_excel("cartera_ficticia.xlsx", sheet_name="cartera")

# 2. Mirar los datos
print("Primeras filas de la cartera:")
print(cartera.head())
print(f"\nTotal de posiciones: {len(cartera)}")

# 3. Calcular el valor de cada posición (versión simple: cantidad x precio)
cartera["valor"] = cartera["cantidad"] * cartera["precio"]

# 4. Resumir el valor por fondo
resumen = cartera.groupby("fondo")["valor"].sum().reset_index()
print("\nValor por fondo:")
print(resumen)

# 5. Guardar el resultado en un Excel nuevo
resumen.to_excel("resumen_por_fondo.xlsx", index=False)
print("\nListo: se creó resumen_por_fondo.xlsx")
