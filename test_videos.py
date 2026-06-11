from app.database import crear_tablas, guardar_snapshot
from datetime import date

from app.youtube import (
    get_channel_stats,
    get_uploads_playlist,
    get_videos_from_playlist,
    get_video_stats
)

CHANNEL_ID = "UCoq9sg4w6z0P0XfkkG277MQ"

# ==========================
# DATOS DEL CANAL
# ==========================
channel = get_channel_stats(CHANNEL_ID)

# ESTRUCTURA INTERNA: canal_snapshot
canal_snapshot = {
    "canal_id": CHANNEL_ID,
    "nombre": channel["channel_name"],
    "suscriptores": channel["subscribers"],
    "vistas_totales": channel["views"],
    "fecha_snapshot": str(date.today())
}

# Crear tabla si no existe
crear_tablas()

# Guardar snapshot
guardar_snapshot(
    canal_snapshot["canal_id"],
    canal_snapshot["nombre"],
    canal_snapshot["suscriptores"],
    canal_snapshot["vistas_totales"],
    canal_snapshot["fecha_snapshot"]
)

print("✅ Snapshot guardado en la base de datos")

print("\n=== CANAL ===")
print("Nombre:", canal_snapshot["nombre"])
print("Suscriptores:", canal_snapshot["suscriptores"])
print("Vistas totales:", canal_snapshot["vistas_totales"])
print("Videos:", channel["videos"])

# ==========================
# PLAYLIST DE UPLOADS
# ==========================
playlist_id = get_uploads_playlist(CHANNEL_ID)

print("\nPlaylist:", playlist_id)

# ==========================
# OBTENER VIDEOS
# ==========================
videos = get_videos_from_playlist(
    playlist_id,
    max_results=10
)

video_ids = [video["video_id"] for video in videos]

# ==========================
# ESTADÍSTICAS DE VIDEOS
# ==========================
stats = get_video_stats(video_ids)

# ESTRUCTURA INTERNA: videos_normalizados
videos_normalizados = []

for video in videos:
    video_id = video["video_id"]

    video_normalizado = {
        "video_id": video_id,
        "titulo": video["title"],
        "vistas": stats.get(video_id, {}).get("views", 0),
        "likes": stats.get(video_id, {}).get("likes", 0),
        "comentarios": stats.get(video_id, {}).get("comments", 0),
        "fecha_publicacion": video["published_at"]
    }

    videos_normalizados.append(video_normalizado)

print("\n=== ÚLTIMOS VIDEOS ===\n")

for video in videos_normalizados:
    print(video)