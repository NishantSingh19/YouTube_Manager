from flask import Flask, render_template, request
import os
import random
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect("manager.db",check_same_thread=False)
cursor = conn.cursor()

cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos(
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,   
            description TEXT NOT NULL,
            duration TEXT NOT NULL
        )
''')

@app.route("/", methods=["GET", "POST"])
def home():
    return render_template("base.html")

@app.route("/add", methods=["GET", "POST"])
def add_videos():
    images = os.listdir("static/images")
    choice = random.choice(images)

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        duration = random.randint(3,59)
        seconds = random.randint(10,59)

        cursor.execute("INSERT INTO videos (title,description, duration) VALUES (?,?,?)",(title,description,f"{duration}:{seconds}"))
        conn.commit()
    return render_template("add.html", choice=choice)

@app.route("/show", methods=["GET"])
def show_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()
    conn.commit()

    videos_with_images = []
    images = os.listdir("static/images")
    for video in videos:
        choice = random.choice(images)
        videos_with_images.append((video,choice))

    if videos_with_images == []:
        return render_template("show.html", h2="🕒 No videos posted yet")
    return render_template("show.html", choice=choice, videos=videos_with_images, h2="🕒 Your recently posted videos")

@app.route("/update", methods=["GET"])
def update_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()
    conn.commit()

    videos_with_images = []
    images = os.listdir("static/images")
    for video in videos:
        choice = random.choice(images)
        videos_with_images.append((video,choice))

    if videos_with_images == []:
        return render_template("update.html", h2="🕒 No videos for update")
    return render_template("update.html", choice=choice, videos=videos_with_images, h2="🕒 Your recently posted videos")

@app.route("/delete", methods=["GET"])
def delete_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()
    conn.commit()

    videos_with_images = []
    images = os.listdir("static/images")
    for video in videos:
        choice = random.choice(images)
        videos_with_images.append((video,choice))

    if videos_with_images == []:
        return render_template("delete.html", h2="🕒 No videos for delete")
    return render_template("delete.html", choice=choice, videos=videos_with_images, h2="⚠️ Your recently posted videos")

@app.route("/update/<int:id>", methods=["GET", "POST"])
def edit_videos(id):
    cursor.execute("SELECT * FROM videos WHERE id=?", (id,))
    video = cursor.fetchone()
    
    images = os.listdir("static/images")
    choice = random.choice(images)

    if request.method == "POST":
        title = request.form.get("title")
        description = request.form.get("description")
        
        cursor.execute("UPDATE videos SET title=?, description=? WHERE id=?", (title, description, id))
        conn.commit()
        return render_template("show.html", h2="✅ Video updated successfully")

    return render_template("edit.html", choice=choice, video=video)

@app.route("/delete/<int:id>", methods=["GET", "POST"])
def del_videos(id):
    cursor.execute("SELECT * FROM videos WHERE id=?", (id,))
    video = cursor.fetchone()

    images = os.listdir("static/images")
    choice = random.choice(images)

    if request.method == "POST":
        cursor.execute("DELETE FROM videos WHERE id=?", (id,))
        conn.commit()

        # refresh list
        cursor.execute("SELECT * FROM videos")
        videos = cursor.fetchall()
        videos_with_images = [(v, random.choice(images)) for v in videos]

        if not videos_with_images:
            return render_template("show.html", h2="🕒 No videos posted yet")

        return render_template("show.html", h2="✅ Video deleted successfully", videos=videos_with_images)

    return render_template("remove.html", choice=choice, video=video)



if __name__ == "__main__":
    app.run(debug=True)
