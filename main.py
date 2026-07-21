import numpy as np
from pathlib import Path
from waggle.plugin import Plugin
from waggle.data.vision import Camera


def compute_mean_color(image):
    return np.mean(image, (0, 1)).astype(float)


def main():
    with Plugin() as plugin:
        with Camera(device="rtsp://admin:Sysadmin25!!@10.107.0.233:10008/h264Preview_01_main") as camera:
            snapshot = camera.snapshot()

        mean_color = compute_mean_color(snapshot.data)
        r, g, b = mean_color

        plugin.publish("env.mean_color.r", float(r), timestamp=snapshot.timestamp)
        plugin.publish("env.mean_color.g", float(g), timestamp=snapshot.timestamp)
        plugin.publish("env.mean_color.b", float(b), timestamp=snapshot.timestamp)

        snapshot.save("snapshot.jpg")
        plugin.upload_file("snapshot.jpg", timestamp=snapshot.timestamp)


if __name__ == "__main__":
    main()
