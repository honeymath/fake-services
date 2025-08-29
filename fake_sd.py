from flask import Flask, request, jsonify
import base64
from io import BytesIO
from PIL import Image
import random

app = Flask(__name__)

# 生成一张彩色方块图并转为 base64
def generate_base64_image(color=None):
    img = Image.new('RGB', (512, 512), color or random_color())
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode('utf-8')

def random_color():
    return tuple(random.randint(0, 255) for _ in range(3))

# 缓存一张启动时生成的图像
dummy_image_b64 = generate_base64_image()

@app.route('/sdapi/v1/txt2img', methods=['POST'])
def txt2img():
    print("[fake_sd] Received /txt2img request")
    return jsonify({
        "images": [dummy_image_b64],
        "parameters": {},
        "info": "{}"
    })

@app.route('/controlnet/model_list', methods=['GET'])
def model_list():
    print("[fake_sd] Received /model_list request")
    return jsonify({
        "model_list": ["control_v11p_sd15_canny", "fake_model_v1"]
    })

@app.route('/rembg', methods=['POST'])
def rembg():
    print("[fake_sd] Received /rembg request")
    return jsonify({
        "image": dummy_image_b64
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860)