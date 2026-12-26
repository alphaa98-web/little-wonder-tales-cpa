
from PIL import Image, ImageDraw, ImageFont
import os
import subprocess

W, H = 720, 1280
os.makedirs("output", exist_ok=True)

def get_font(size):
    return ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        size
    )

def create_scene(index, title, message):
    img = Image.new("RGB", (W, H), (135, 205, 245))
    d = ImageDraw.Draw(img)

    d.rectangle((0, 900, W, H), fill=(95, 175, 90))
    d.ellipse((520, 100, 650, 230), fill=(255, 220, 80))

    # Apple character
    d.ellipse((190, 480, 530, 850), fill=(220, 35, 45))
    d.rectangle((350, 420, 375, 520), fill=(100, 65, 30))
    d.ellipse((360, 410, 460, 475), fill=(50, 160, 70))

    # Eyes
    d.ellipse((275, 610, 330, 680), fill="white")
    d.ellipse((390, 610, 445, 680), fill="white")
    d.ellipse((295, 630, 315, 665), fill="black")
    d.ellipse((410, 630, 430, 665), fill="black")

    # Smile
    d.arc((310, 660, 410, 750), 0, 180, fill="black", width=8)

    # Text
    d.rounded_rectangle((35, 60, 685, 320), radius=30, fill="white")
    d.text((65, 100), title, font=get_font(34), fill=(180, 30, 40))
    d.text((65, 190), message, font=get_font(23), fill=(35, 55, 70))

    img.save(f"output/scene{index}.png")

scenes = [
    ("The Little Red Apple", "A little apple felt lonely."),
    ("A New Friend", "A little bird came to visit!"),
    ("The Happy Apple", "Friendship makes life brighter!")
]

for i, scene in enumerate(scenes):
    create_scene(i, *scene)

# Create video clips
for i in range(3):
    subprocess.run([
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", f"output/scene{i}.png",
        "-t", "10",
        "-r", "25",
        "-vf", "scale=720:1280,format=yuv420p",
        "-pix_fmt", "yuv420p",
        f"output/clip{i}.mp4"
    ], check=True)

with open("output/list.txt", "w") as f:
    for i in range(3):
        f.write(f"file 'clip{i}.mp4'\n")

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", "output/list.txt",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "output/Little-Wonder-Tales.mp4"
], check=True, cwd="output")

print("Little Wonder Tales video created!")
