from app.database import obtener_snapshots

print("\n=== SNAPSHOTS GUARDADOS ===\n")

for fila in obtener_snapshots():
    print(fila)