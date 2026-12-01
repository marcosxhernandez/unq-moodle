"""Genera archivos/Recuperatorio_Yerba_ventas.csv y _productos.csv
(Recuperatorio del 2° Parcial, Clase 17). Datos ficticios, semilla fija.
Defectos deliberados: 5 celdas con espacios sobrantes y 1 fila repetida (V-112)."""
import csv, random, datetime as dt
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "archivos"
random.seed(20261201)
PRODUCTOS = [("Y-01","Yerba con palo 1 kg",4200),("Y-02","Yerba sin palo 1 kg",4800),("Y-03","Yerba orgánica 500 g",3500),("Y-04","Yerba compuesta 500 g",2600),("Y-05","Mate cocido x50",1900),("Y-06","Yerba suave 1 kg",4500)]
PROVINCIAS = ["Buenos Aires","Córdoba","Santa Fe","Mendoza","Misiones"]

def filas():
    random.seed(20261201)
    rows = []
    for i, d in enumerate(sorted(random.sample(range(1,181),40))):
        f = dt.date(2026,1,1) + dt.timedelta(d-1)
        rows.append([f"V-{101+i}", f"{f.day}/{f.month}/{f.year}", random.choice(PRODUCTOS)[0], random.choice(PROVINCIAS), random.randrange(50,1501,50)])
    sucias = [r[:] for r in rows]
    for k, c in [(4,2),(17,2),(8,3),(31,3)]:
        sucias[k][c] += " "
    sucias[23][3] = " " + sucias[23][3]
    sucias.insert(15, sucias[11][:])
    return rows, sucias

def escribir(nombre, encabezado, datos):
    with open(OUT/nombre, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(encabezado); w.writerows(datos)

if __name__ == "__main__":
    _, sucias = filas()
    escribir("Recuperatorio_Yerba_ventas.csv", ["id_venta","fecha","cod_producto","provincia","paquetes"], sucias)
    escribir("Recuperatorio_Yerba_productos.csv", ["cod_producto","producto","precio"], PRODUCTOS)
