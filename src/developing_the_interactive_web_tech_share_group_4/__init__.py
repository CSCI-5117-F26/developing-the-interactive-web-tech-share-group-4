from flask import Flask, redirect,render_template, request, jsonify, url_for,current_app
from botocore.exceptions import BotoCoreError, ClientError
from werkzeug.utils import secure_filename
from .storage import r2
import os
from uuid import uuid4
app = Flask(__name__)


@app.route('/')
def index():
    return render_template("home.html")

@app.route("/upload-video", methods=["GET","POST"])
def upload_video():
    if request.method == "GET":
        return render_template("index.html")
    video = request.files.get("video_file")

    if video is None or not video.filename:
        return jsonify(error="No video selected."), 400

    try:
        video_key = upload_video_to_cloud(video)
    except ValueError as error:
        return jsonify(error=str(error)), 400
    except (BotoCoreError, ClientError):
        current_app.logger.exception("Video upload to R2 failed")
        return jsonify(error="Video upload failed. Please try again."), 502

    return jsonify(video_key=video_key)

@app.route("/play-video", methods=["GET", "POST"])
def play_video():
    if request.method == "GET":
        return render_template("play_video.html")

@app.route("/generate-video-url", methods=["GET", "POST"])
def generate_video_url():
    video_key = request.form.get("video_key", "").strip()

    if not video_key:
        return jsonify(error="Please enter a video key."), 400

    try:
        # Replace this with your helper function's name.
        video_url = mediaURL(video_key)
    except (BotoCoreError, ClientError):
        current_app.logger.exception("Failed to generate video URL")
        return jsonify(error="Could not generate the video URL."), 502

    return redirect(video_url, code=303)

@app.route("/delete-video", methods=["GET", "POST"])
def delete_video():
    if request.method == "GET":
        return render_template("delete_video.html")

    video_key = request.form.get("video_key", "").strip()

    if not video_key:
        return jsonify(error="Please enter a video key."), 400

    if not video_key.startswith("techshare/"):
        return jsonify(error="Video key must start with techshare/."), 400

    try:
        r2.delete_object(
            Bucket=os.environ["R2_BUCKET_NAME"],
            Key=video_key
        )
    except (BotoCoreError, ClientError):
        current_app.logger.exception("Video deletion from R2 failed")
        return jsonify(error="Could not delete the video."), 502

    return jsonify(
        message="Delete request completed.",
        video_key=video_key
    )

def mediaURL(key, expires=3600):
    #Turn an R2 file key into a temporary link (valid 1 hour).
    if not key:
        return None
    # Imported here so the app still starts on computers without R2 settings
    from .storage import r2, bucket_name
    return r2.generate_presigned_url(
        "get_object",
        Params={"Bucket": bucket_name, "Key": key},
        ExpiresIn=expires,
    )

def upload_video_to_cloud(video):
    filename = secure_filename(video.filename or "")

    if not filename:
        raise ValueError("Please select a file with a valid filename.")

    # Unique key prevents files with the same name overwriting each other.
    video_key = f"techshare/{uuid4()}-{filename}"

    r2.upload_fileobj(
        Fileobj=video.stream,
        Bucket=os.environ["R2_BUCKET_NAME"],
        Key=video_key,
        ExtraArgs={
            "ContentType": video.mimetype or "application/octet-stream"
        }
    )

    return video_key

