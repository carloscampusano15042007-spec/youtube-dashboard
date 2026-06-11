from flask import Flask, render_template

from app.database import obtener_snapshots
from app.youtube import (
    get_uploads_playlist,
    get_videos_from_playlist,
    get_video_stats
)

app = Flask(__name__)

CHANNEL_ID = "UCoq9sg4w6z0P0XfkkG277MQ"


def calcular_engagement_promedio():
    try:
        playlist_id = get_uploads_playlist(CHANNEL_ID)

        videos = get_videos_from_playlist(
            playlist_id,
            max_results=10
        )

        video_ids = [
            video["video_id"]
            for video in videos
        ]

        stats = get_video_stats(video_ids)

        engagements = []

        for video_id in video_ids:

            vistas = stats.get(video_id, {}).get("views", 0)
            likes = stats.get(video_id, {}).get("likes", 0)
            comentarios = stats.get(video_id, {}).get("comments", 0)

            if vistas > 0:
                engagement = (
                    (likes + comentarios)
                    / vistas
                ) * 100

                engagements.append(engagement)

        if not engagements:
            return "Sin datos"

        promedio = sum(engagements) / len(engagements)

        return f"{promedio:.2f}%"

    except Exception:
        return "Sin datos"


@app.route("/")
def index():

    snapshots = obtener_snapshots()

    engagement_promedio = calcular_engagement_promedio()

    canales = []

    for fila in snapshots:
        canales.append({
            "nombre": fila[2],
            "suscriptores": fila[3],
            "vistas": fila[4],
            "fecha": fila[5],
            "engagement": engagement_promedio
        })

    return render_template(
        "index.html",
        canales=canales
    )


if __name__ == "__main__":
    app.run(debug=True)