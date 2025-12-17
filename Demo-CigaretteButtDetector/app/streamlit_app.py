"""
Streamlit App for Cigarette Butt Detection using Edge Impulse.
"""

import streamlit as st
import os
from PIL import Image, ImageDraw, ImageFont
from typing import Dict, List
from app.api_client import EdgeImpulseAPIClient
import requests
from datetime import datetime
import io
import uuid

TELEGRAM_TOKEN = "8400469924:AAFNLYK9JDchnhMslRiTDgYgtnoeAq_LuEY"
CHAT_ID = "602427548"

def send_telegram_message(message: str):
    url = f"https://api.telegram.org/bot8400469924:AAFNLYK9JDchnhMslRiTDgYgtnoeAq_LuEY/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print("Telegram error:", e)

try:
    api_client = EdgeImpulseAPIClient()
    
    project_info = api_client.get_project_info()
    data_summary = api_client.get_data_summary()
    impulse_info = api_client.get_impulse_info()
    
except ValueError as e:
    st.error(f"Configuration Error: {e}")
    st.stop()

def draw_bounding_boxes(image: Image.Image, bounding_boxes: List[Dict]) -> Image.Image:
    """
    Draw bounding boxes on the image.

    Args:
        image (Image.Image): PIL Image object.
        bounding_boxes (List[Dict]): List of bounding box dictionaries.

    Returns:
        Image.Image: Image with bounding boxes drawn.
    """
    draw = ImageDraw.Draw(image)
    
    image_size = min(image.width, image.height)
    box_width = max(1, image_size // 150)
    font_size = max(36, image_size // 50)
    
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    for box in bounding_boxes:
        label = box.get('label', 'Unknown')
        x = box.get('x', 0)
        y = box.get('y', 0)
        width = box.get('width', 0)
        height = box.get('height', 0)
        score = box.get('score', 0)

        if label == 'CigaretteButt':
            box_color = 'red'
            text_color = 'red'
        elif label == 'not_cigarette':
            box_color = 'blue'
            text_color = 'blue'
        else:
            box_color = 'green'
            text_color = 'green'

        draw.rectangle([x, y, x + width, y + height], outline=box_color, width=box_width)

        text = f"{label}: {score:.2f}"
        text_y = max(0, y - font_size - 5)
        draw.text((x, text_y), text, fill=text_color, font=font)

    return image


def save_result_image_locally(image_pil, filename):
    # Get today's date folder
    today = datetime.now().strftime("%Y-%m-%d")
    folder_path = os.path.join("results", today)

    # Create folder structure if missing
    os.makedirs(folder_path, exist_ok=True)

    # Full save path
    save_path = os.path.join(folder_path, filename)

    # Save the result image
    image_pil.save(save_path, format="JPEG")

    return save_path


def main():
    st.title("Cigarette Butt Detection")
    st.write("Upload an image to detect cigarette butts using Edge Impulse.")
    
    with st.sidebar:
        if project_info.get('success'):
            proj = project_info.get('project', {})
            st.header(f"{proj.get('name', 'Unknown Project')}")
            st.write(f"**By:** {proj.get('owner', 'N/A')}")
            st.write(f"**Category:** {proj.get('category', 'N/A')}")
        else:
            st.error(f"Failed to load project info: {project_info.get('error')}")
        
        st.divider()
        
        if data_summary.get('success'):
            ds = data_summary.get('dataSummary', {})
            st.subheader("Data Summary")
            st.write(f"**Total Samples:** {ds.get('dataCount', 'N/A')}")
            labels = ds.get('labels', [])
            if labels:
                st.write(f"**Labels:** {', '.join(labels)}")
        else:
            st.error(f"Failed to load data summary: {data_summary.get('error')}")
        
        st.divider()
        
        if impulse_info.get('success'):
            impulse = impulse_info.get('impulse', {})
            st.subheader("Model Information")
            st.write(f"**Name:** {impulse.get('name', 'N/A')}")
            
            input_blocks = impulse.get('inputBlocks', [])
            if input_blocks:
                st.write("**Input Blocks:**")
                for block in input_blocks:
                    st.write(f"- {block.get('name', 'Unknown')} ({block.get('type', 'Unknown')})")
            
            learn_blocks = impulse.get('learnBlocks', [])
            if learn_blocks:
                st.write("**Learning Blocks:**")
                for block in learn_blocks:
                    st.write(f"- {block.get('name', 'Unknown')} ({block.get('type', 'Unknown')})")
        else:
            st.error(f"Failed to load impulse info: {impulse_info.get('error')}")
    
    # main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Image Upload")
        uploaded_file = st.file_uploader("Choose an image...", type=['jpg', 'jpeg', 'png'])
        
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption='Uploaded Image', width='stretch')
    
    with col2:
        st.subheader("Detection Results")
        
        if uploaded_file is not None:
            uploaded_file.seek(0)
            
            try:
                with st.spinner('Classifying image...'):
                    result = api_client.classify_image(uploaded_file)
                
                if result.get('success'):
                    bounding_boxes = result.get('boundingBoxes', [])
                    
                    detected_boxes =[box for box in bounding_boxes if box.get("label") == "CigaretteButt"]
                    
                    if detected_boxes:
                        count = len(detected_boxes)
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        
                        message = (
                            f"🚨 Cigarette Butt Detected!\n"
                            f"Time: {timestamp}\n"
                            f"Detections in Image: {count}"
                        )
                        
                        send_telegram_message(message)
                    
                    if bounding_boxes:
                        image_with_boxes = draw_bounding_boxes(image.copy(), bounding_boxes)
                        st.image(image_with_boxes, caption='Detection Results', width='stretch')
                        
                        result_filename = f"result_{uuid.uuid4()}.jpg"
                        local_save_path = save_result_image_locally(image_with_boxes, result_filename)

                        st.success(f"Result image saved locally: {local_save_path}")

                        
                        st.subheader("Detection Details")
                        for i, box in enumerate(bounding_boxes):
                            with st.expander(f"Detection {i+1}: {box['label']} ({box['score']:.2f})"):
                                st.write(f"**Label:** {box['label']}")
                                st.write(f"**Confidence:** {box['score']:.2f}")
                                st.write(f"**Position:** x={box['x']}, y={box['y']}")
                                st.write(f"**Size:** {box['width']}x{box['height']}")
                    else:
                        st.info("No cigarette butts detected in the image.")
                    
                    with st.expander("Raw API Response"):
                        st.json(result)
                else:
                    st.error(f"API Error: {result.get('error', 'Unknown error')}")
                    
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
        else:
            st.info("Please upload an image to see detection results.")

if __name__ == '__main__':
    main()