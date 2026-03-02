# wsgi.py   ← должен лежать рядом с app.py
from app import app

# Это опционально, но полезно оставить
if __name__ == "__main__":
    app.run()
