"""
AI分析模块
生成人物AI印象、识别事件、分析关系
"""
import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL


class AIAnalyzer:
    """AI分析器"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or OPENAI_API_KEY
        self.client = None
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
    
    def generate_person_impression(self, person_data: Dict[str, Any]) -> str:
        """生成人物AI印象"""
        if not self.api_key or not self.client:
            # 如果没有API密钥，返回默认印象
            return "暂无AI印象（需要配置OpenAI API密钥）"
        
        try:
            # 构建提示词
            prompt = f"""基于以下信息，生成一个关于这个人的AI印象总结，包括性格特点、兴趣爱好、社交习惯等：

姓名：{person_data.get('name', '未知')}
昵称：{person_data.get('nickname', '无')}
手机：{person_data.get('phone', '无')}
相关照片数量：{person_data.get('photo_count', 0)}
聊天记录关键词：{', '.join(person_data.get('chat_keywords', []))}

请用简洁的中文总结这个人的特点（100-200字）："""
            
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": "你是一个专业的人物关系分析师，擅长从数据中提取人物特征。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating AI impression: {e}")
            return f"AI印象生成失败：{str(e)}"
    
    def identify_events(self, photos: List[Dict[str, Any]], 
                       chat_records: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """识别重要事件"""
        events = []
        
        # 从照片元数据中提取事件
        photo_dates = {}
        for photo in photos:
            metadata = photo.get('metadata', {})
            date_taken = metadata.get('date_taken')
            if date_taken:
                date_key = date_taken[:10]  # 提取日期部分
                if date_key not in photo_dates:
                    photo_dates[date_key] = []
                photo_dates[date_key].append(photo)
        
        # 识别可能的事件（同一天多张照片可能是重要事件）
        for date, photos_on_date in photo_dates.items():
            if len(photos_on_date) >= 3:  # 同一天3张以上照片认为是事件
                events.append({
                    'type': 'photo_event',
                    'date': date,
                    'description': f"{date}的重要时刻（{len(photos_on_date)}张照片）",
                    'photos': [p['metadata']['path'] for p in photos_on_date],
                    'participants': []  # 可以从人脸识别结果中提取
                })
        
        # 从聊天记录中提取事件（简单示例）
        for chat in chat_records:
            text = chat.get('raw_text', '')
            # 简单的关键词匹配（实际应用中需要更复杂的NLP）
            event_keywords = ['生日', '旅行', '聚会', '结婚', '毕业', '节日']
            for keyword in event_keywords:
                if keyword in text:
                    events.append({
                        'type': 'chat_event',
                        'date': chat.get('extracted_at', ''),
                        'description': f"聊天中提到：{keyword}",
                        'source': chat.get('path', '')
                    })
                    break
        
        return events
    
    def analyze_relationships(self, persons: List[Dict[str, Any]], 
                            events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """分析人物关系"""
        relationships = []
        
        # 基于共同事件建立关系
        person_event_map = {}
        for event in events:
            participants = event.get('participants', [])
            for person in participants:
                if person not in person_event_map:
                    person_event_map[person] = []
                person_event_map[person].append(event['id'] if 'id' in event else event['date'])
        
        # 找出共同参与事件的人（建立关系）
        person_list = list(person_event_map.keys())
        for i, person1 in enumerate(person_list):
            for person2 in person_list[i+1:]:
                common_events = set(person_event_map[person1]) & set(person_event_map[person2])
                if common_events:
                    relationships.append({
                        'source': person1,
                        'target': person2,
                        'type': 'co_event',
                        'weight': len(common_events),
                        'description': f"共同参与{len(common_events)}个事件"
                    })
        
        return relationships


class GraphBuilder:
    """关系图谱构建器"""
    
    def __init__(self, ai_analyzer: AIAnalyzer):
        self.ai_analyzer = ai_analyzer
    
    def build_graph(self, extracted_data: Dict[str, Any]) -> Dict[str, Any]:
        """构建关系图谱"""
        # 提取人物节点
        persons = {}
        
        # 从联系人中提取
        for contact in extracted_data.get('contacts', []):
            person_id = contact.get('phone') or contact.get('name')
            if person_id:
                persons[person_id] = {
                    'id': person_id,
                    'type': 'person',
                    'name': contact.get('name', ''),
                    'nickname': contact.get('nickname', ''),
                    'phone': contact.get('phone', ''),
                    'id_card': contact.get('id_card', ''),
                    'email': contact.get('email', ''),
                    'photo_count': 0,
                    'chat_keywords': []
                }
        
        # 从人物图集中提取
        for person_name, photos in extracted_data.get('people_albums', {}).items():
            person_id = person_name
            if person_id not in persons:
                persons[person_id] = {
                    'id': person_id,
                    'type': 'person',
                    'name': person_name,
                    'nickname': '',
                    'phone': '',
                    'id_card': '',
                    'email': '',
                    'photo_count': len(photos),
                    'chat_keywords': []
                }
            else:
                persons[person_id]['photo_count'] = len(photos)
        
        # 从照片中提取人物（通过人脸识别）
        face_to_person = {}
        for photo in extracted_data.get('photos', []):
            faces = photo.get('faces', [])
            for face in faces:
                # 这里简化处理，实际应该进行人脸匹配
                face_id = f"face_{face['face_id']}"
                if face_id not in face_to_person:
                    # 创建临时人物节点
                    person_id = f"person_from_photo_{face['face_id']}"
                    if person_id not in persons:
                        persons[person_id] = {
                            'id': person_id,
                            'type': 'person',
                            'name': f"照片中的人物{face['face_id']}",
                            'nickname': '',
                            'phone': '',
                            'id_card': '',
                            'email': '',
                            'photo_count': 1,
                            'chat_keywords': []
                        }
        
        # 添加"我"这个节点
        persons['me'] = {
            'id': 'me',
            'type': 'person',
            'name': '我',
            'nickname': '我',
            'phone': '',
            'id_card': '',
            'email': '',
            'photo_count': 0,
            'chat_keywords': []
        }
        
        # 生成AI印象
        for person_id, person_data in persons.items():
            if person_id != 'me':
                person_data['ai_impression'] = self.ai_analyzer.generate_person_impression(person_data)
            else:
                person_data['ai_impression'] = "这是您本人"
        
        # 识别事件
        events = self.ai_analyzer.identify_events(
            extracted_data.get('photos', []),
            extracted_data.get('wechat_screenshots', [])
        )
        
        # 为事件添加ID
        for i, event in enumerate(events):
            event['id'] = f"event_{i}"
            event['type'] = 'event'
        
        # 分析关系
        relationships = self.ai_analyzer.analyze_relationships(
            list(persons.values()),
            events
        )
        
        # 构建图谱数据
        nodes = []
        edges = []
        
        # 添加人物节点
        for person in persons.values():
            nodes.append({
                'id': person['id'],
                'type': 'person',
                'label': person.get('name') or person.get('nickname') or person['id'],
                'data': person
            })
        
        # 添加事件节点
        for event in events:
            nodes.append({
                'id': event['id'],
                'type': 'event',
                'label': event.get('description', '事件'),
                'data': event
            })
        
        # 添加关系边
        for rel in relationships:
            edges.append({
                'source': rel['source'],
                'target': rel['target'],
                'type': rel['type'],
                'weight': rel.get('weight', 1),
                'label': rel.get('description', '')
            })
        
        # 添加人物-事件关系
        for event in events:
            participants = event.get('participants', [])
            if not participants:
                # 如果没有参与者信息，连接到"我"
                edges.append({
                    'source': 'me',
                    'target': event['id'],
                    'type': 'participates',
                    'weight': 1,
                    'label': '参与'
                })
        
        return {
            'nodes': nodes,
            'edges': edges
        }

