# THE SHADOW CODE — Cinematic Python Prototype

## Run locally
1. Install Python 3.10 or newer.
2. Run: `pip install -r requirements.txt`
3. Run: `streamlit run app.py`

## Deploy
Push `app.py` and `requirements.txt` to a GitHub repository, then create a Streamlit Community Cloud app using `app.py` as the main file.

The 3D portal uses Three.js from a CDN, so the 3D scene needs an internet connection. The puzzle game still works if the 3D library does not load.

This is a prototype: scores are local to the current session. It does not yet have global accounts, real multiplayer, or TikTok LIVE comment integration.
