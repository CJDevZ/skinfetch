import base64
import uuid

import requests
import flask
from flask import request, json
from PIL import Image
from io import BytesIO
import numpy as np

app = flask.Flask(__name__)
areas = {
    "head": (0, 0, 32, 0, 8, 8, 8),
    "torso": (16, 16, 16, 32, 8, 12, 4),
    "left_arm": (32, 48, 48, 48, 4, 12, 4),
    "left_arm_slim": (32, 48, 48, 48, 3, 12, 4),
    "right_arm": (40, 16, 40, 32, 4, 12, 4),
    "right_arm_slim": (40, 16, 40, 32, 3, 12, 4),
    "left_leg": (16, 48, 0, 48, 4, 12, 4),
    "right_leg": (0, 16, 0, 32, 4, 12, 4),
}


def get_uuid(data: list[int]):
    return uuid.UUID(int=((data[0] & 0xFFFFFFFF) << 96) | ((data[1] & 0xFFFFFFFF) << 64) | ((data[2] & 0xFFFFFFFF) << 32) | (data[3] & 0xFFFFFFFF))


@app.post('/fetch')
def fetch():
    data = request.get_json()
    part = data['part']
    textures = json.loads(base64.b64decode(data['textures']))
    player = textures["profileId"]
    slim = textures["textures"]["SKIN"].get("metadata", {}).get("model", "wide") == 'slim'
    x, y, x1, y1, sx, sy, sz = areas[part + "_slim" if slim and part in ("left_arm", "right_arm") else part]

    url = f"https://mineskin.eu/skin/{player}"

    response = requests.get(url)
    response.raise_for_status()

    image = Image.open(BytesIO(response.content))
    if image.size != (64, 64):
        return "wrong size", 400

    pixels = np.array(image)

    area1 = np.concatenate((
        pixels[y:y + sz, x + sz:x + sz + sx * 2].reshape(-1, 4),
        pixels[y+sz:y+sz+sy, x:x+(sx+sz)*2].reshape(-1, 4)
    ), axis=0)
    area2 = np.concatenate((
        pixels[y1:y1 + sz, x1 + sz:x1 + sz + sx * 2].reshape(-1, 4),
        pixels[y1 + sz:y1 + sz + sy, x1:x1 + (sx + sz) * 2].reshape(-1, 4)
    ), axis=0)

    combined = np.concatenate((area1, area2), axis=0)

    rgb_int = (
        (combined[:, 0].astype(np.uint32) << 16) |
        (combined[:, 1].astype(np.uint32) << 8) |
        combined[:, 2].astype(np.uint32)
    )

    rgb_list = rgb_int.flatten().tolist()

    bool_list = ((area2[:, 3] != 0) | 0).flatten().tolist()

    return {
        "uuid": uuid.UUID(hex=player),
        "part": part,
        "slim": slim,
        "data": {
            "colors": rgb_list,
            "flags": bool_list,
        }
    }, 200


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
