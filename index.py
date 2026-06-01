from app import app

# Vercel serverless function entry point
handler = app

if __name__ == "__main__":
    app.run()