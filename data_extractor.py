"""
数据提取模块
从联系人、相册图片、人物图集、微信聊天截图中提取信息
"""
import json
import os
from datetime import datetime
from typing import List, Dict, Any
from PIL import Image
import pytesseract
import face_recognition
import cv2
import numpy as np


class ContactsExtractor:
    """联系人数据提取器"""
    
    @staticmethod
    def extract_from_json(file_path: str) -> List[Dict[str, Any]]:
        """从JSON文件提取联系人"""
        if not os.path.exists(file_path):
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        contacts = []
        if isinstance(data, list):
            for contact in data:
                contacts.append({
                    'name': contact.get('name', ''),
                    'nickname': contact.get('nickname', ''),
                    'phone': contact.get('phone', ''),
                    'id_card': contact.get('id_card', ''),
                    'email': contact.get('email', ''),
                    'source': 'contacts'
                })
        return contacts


class PhotoExtractor:
    """相册图片提取器"""
    
    @staticmethod
    def extract_metadata(image_path: str) -> Dict[str, Any]:
        """提取图片元数据"""
        try:
            img = Image.open(image_path)
            exif_data = img._getexif() if hasattr(img, '_getexif') else {}
            
            metadata = {
                'path': image_path,
                'filename': os.path.basename(image_path),
                'size': img.size,
                'format': img.format,
                'date_taken': None
            }
            
            # 提取EXIF日期信息
            if exif_data:
                date_tag = 306  # DateTime
                if date_tag in exif_data:
                    metadata['date_taken'] = exif_data[date_tag]
            
            return metadata
        except Exception as e:
            print(f"Error extracting metadata from {image_path}: {e}")
            return {'path': image_path, 'error': str(e)}
    
    @staticmethod
    def detect_faces(image_path: str) -> List[Dict[str, Any]]:
        """检测图片中的人脸"""
        try:
            image = face_recognition.load_image_file(image_path)
            face_locations = face_recognition.face_locations(image)
            face_encodings = face_recognition.face_encodings(image, face_locations)
            
            faces = []
            for i, (location, encoding) in enumerate(zip(face_locations, face_encodings)):
                top, right, bottom, left = location
                faces.append({
                    'face_id': i,
                    'location': {'top': top, 'right': right, 'bottom': bottom, 'left': left},
                    'encoding': encoding.tolist()  # 转换为列表以便JSON序列化
                })
            
            return faces
        except Exception as e:
            print(f"Error detecting faces in {image_path}: {e}")
            return []


class PeopleAlbumExtractor:
    """相册人物图集提取器"""
    
    @staticmethod
    def extract_from_directory(directory_path: str) -> Dict[str, List[str]]:
        """从目录中提取人物图集（假设每个子目录代表一个人）"""
        people_albums = {}
        
        if not os.path.exists(directory_path):
            return people_albums
        
        for person_name in os.listdir(directory_path):
            person_path = os.path.join(directory_path, person_name)
            if os.path.isdir(person_path):
                photos = []
                for filename in os.listdir(person_path):
                    if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                        photos.append(os.path.join(person_path, filename))
                if photos:
                    people_albums[person_name] = photos
        
        return people_albums


class WeChatExtractor:
    """微信聊天截图提取器"""
    
    @staticmethod
    def extract_text_from_screenshot(image_path: str) -> Dict[str, Any]:
        """从微信聊天截图中提取文本"""
        try:
            # 使用OCR提取文本
            image = Image.open(image_path)
            text = pytesseract.image_to_string(image, lang='chi_sim+eng')
            
            # 简单的聊天记录解析（实际应用中需要更复杂的NLP处理）
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            
            return {
                'path': image_path,
                'raw_text': text,
                'lines': lines,
                'extracted_at': datetime.now().isoformat()
            }
        except Exception as e:
            print(f"Error extracting text from {image_path}: {e}")
            return {'path': image_path, 'error': str(e)}
    
    @staticmethod
    def extract_from_directory(directory_path: str) -> List[Dict[str, Any]]:
        """从目录中提取所有聊天截图"""
        screenshots = []
        
        if not os.path.exists(directory_path):
            return screenshots
        
        for filename in os.listdir(directory_path):
            if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                file_path = os.path.join(directory_path, filename)
                screenshot_data = WeChatExtractor.extract_text_from_screenshot(file_path)
                screenshots.append(screenshot_data)
        
        return screenshots


class DataExtractor:
    """统一的数据提取接口"""
    
    def __init__(self, config):
        self.config = config
    
    def extract_all(self) -> Dict[str, Any]:
        """提取所有数据"""
        result = {
            'contacts': [],
            'photos': [],
            'people_albums': {},
            'wechat_screenshots': []
        }
        
        # 提取联系人
        if os.path.exists(self.config.CONTACTS_PATH):
            result['contacts'] = ContactsExtractor.extract_from_json(
                self.config.CONTACTS_PATH
            )
        
        # 提取相册图片
        if os.path.exists(self.config.PHOTOS_PATH):
            for filename in os.listdir(self.config.PHOTOS_PATH):
                if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    photo_path = os.path.join(self.config.PHOTOS_PATH, filename)
                    metadata = PhotoExtractor.extract_metadata(photo_path)
                    faces = PhotoExtractor.detect_faces(photo_path)
                    result['photos'].append({
                        'metadata': metadata,
                        'faces': faces
                    })
        
        # 提取人物图集
        if os.path.exists(self.config.PEOPLE_ALBUMS_PATH):
            result['people_albums'] = PeopleAlbumExtractor.extract_from_directory(
                self.config.PEOPLE_ALBUMS_PATH
            )
        
        # 提取微信聊天截图
        if os.path.exists(self.config.WECHAT_SCREENSHOTS_PATH):
            result['wechat_screenshots'] = WeChatExtractor.extract_from_directory(
                self.config.WECHAT_SCREENSHOTS_PATH
            )
        
        return result

