


img_path = "sucai/Images"
name_to_id={}
import json

import os

import Image


annotation_id_to_info = {}
name_to_id={}
category_id_to_name={}
load_json ()


json_path = "sucai/img.json"
def main():
    for file_name in os.listdir(img_path):
        if file_name.endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            print(f"Processing image: {file_name}")
            img_id = name_to_id.get(file_name)
            annotation_info = annotation_id_to_info.get(img_id)
            x_min, y_min, width, height=annotation_info.get("bbox")
            category_id= annotation_info.get("category_id")
            x_max = x_min + width
            y_max = y_min + height
            image_path = os.path.join(img_path, file_name)
            try:
                with Image.open(image_path) as img:
                    # 确保坐标为整数（PIL裁剪需要整数坐标）
                    x_min, y_min, x_max, y_max = map(int, [x_min, y_min, x_max, y_max])
                    # 裁剪区域：(left, upper, right, lower)
                    cropped_img = img.crop((x_min, y_min, x_max, y_max))
                    # 保存裁剪后的图片
                    cropped_img.save(image_path)
                    print(f"已保存裁剪图片：{image_path}")

            except Exception as e:
                print(f"处理图片 {file_name} 时出错：{e}")

    return

    # Here you can add any processing you want to do with the image
    # For example, you could open the image using PIL or OpenCV
    # img = Image.open(os.path.join(img_path, file_name))
    # img.show()  # Display the image


def load_json():
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        for image in data['images']:
            file_name = image['file_name']
            img_id = image['id']
            name_to_id[file_name] = img_id
        for category in data['categories']:
            cat_id = category['id']
            cat_name = category['name']
            category_id_to_name[cat_id] = cat_name
        for annotation in data['annotations']:
            ann_id = annotation['id']
            annotation_id_to_info[ann_id] = annotation


def process_image(image_path):
    # This function should process the image and return a prompt for the AI model
    # For now, we will just return a placeholder prompt
    return f"Process the image at {image_path}."

def

def get_ai_response(prompt):
    # This function should call your AI model to get a response based on the prompt
    # For now, we will just return a placeholder response
    return "This is a placeholder response from the AI model."