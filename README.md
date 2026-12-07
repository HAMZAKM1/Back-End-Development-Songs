# Back-End-Development-Songs

Backend REST API service for managing songs in the Djirection application.

## Project Structure

* `app.py` — Application entry point and route handlers for song operations.
* `Dockerfile` — Container build configuration for deploying the service.
* `requirements.txt` — Python dependencies required to run the service.
* `bin/` — Helper scripts and executables.
* `data/` — Sample or backing dataset files used by the service.
* `songs-ex1-health-curl` — Curl verification script for the health endpoint.
* `songs-ex2-get-songs-curl` — Curl verification script for retrieving songs.
* `songs-ex5-put-song-passing` — Curl verification script for updating/putting a song.
* `songs-ex6-delete-song-passing` — Curl verification script for deleting a song.

## Setup & Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
