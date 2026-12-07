import json
import os
from flask import Flask, jsonify, request
from pymongo import MongoClient

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017/")
DB_NAME = os.getenv("MONGO_DB", "songsdb")
COLLECTION_NAME = os.getenv("MONGO_COLLECTION", "songs")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
songs_col = db[COLLECTION_NAME]


def seed_if_empty():
    try:
        if songs_col.count_documents({}) == 0:
            seed_path = os.path.join(os.path.dirname(__file__), "data", "songs.json")
            if os.path.exists(seed_path):
                with open(seed_path, "r", encoding="utf-8") as f:
                    items = json.load(f)
                if items:
                    songs_col.insert_many(items)
    except Exception:
        pass


seed_if_empty()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "songs"}), 200


@app.route("/song", methods=["GET"])
def get_songs():
    seed_if_empty()
    songs = list(songs_col.find({}, {"_id": 0}))
    return jsonify({"songs": songs, "count": len(songs)}), 200


@app.route("/song/<song_id>", methods=["GET"])
def get_song_by_id(song_id):
    song = songs_col.find_one({"id": str(song_id)}, {"_id": 0})
    if not song:
        return jsonify({"error": "Song not found"}), 404
    return jsonify(song), 200


@app.route("/song", methods=["POST"])
def add_song():
    payload = request.get_json(silent=True) or {}
    if not payload.get("id") or not payload.get("title"):
        return jsonify({"error": "Fields 'id' and 'title' are required"}), 400
    doc = {
        "id": str(payload["id"]),
        "title": payload["title"],
        "artist": payload.get("artist", "Unknown Artist"),
        "album": payload.get("album", "Single"),
        "year": payload.get("year", 2026),
    }
    songs_col.update_one({"id": doc["id"]}, {"$set": doc}, upsert=True)
    return jsonify({"message": "Song saved", "song": doc}), 201


@app.route("/song/<song_id>", methods=["PUT"])
def update_song(song_id):
    payload = request.get_json(silent=True) or {}
    existing = songs_col.find_one({"id": str(song_id)}, {"_id": 0})
    if not existing:
        return jsonify({"error": "Song not found"}), 404
    updated = {
        "id": str(song_id),
        "title": payload.get("title", existing["title"]),
        "artist": payload.get("artist", existing.get("artist", "Unknown Artist")),
        "album": payload.get("album", existing.get("album", "Single")),
        "year": payload.get("year", existing.get("year", 2026)),
    }
    songs_col.update_one({"id": str(song_id)}, {"$set": updated})
    return jsonify({"message": "Song updated", "song": updated}), 200


@app.route("/song/<song_id>", methods=["DELETE"])
def delete_song(song_id):
    result = songs_col.delete_one({"id": str(song_id)})
    if result.deleted_count == 0:
        return jsonify({"error": "Song not found"}), 404
    return jsonify({"message": "Song deleted", "id": str(song_id)}), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8080"))
    app.run(host="0.0.0.0", port=port)
