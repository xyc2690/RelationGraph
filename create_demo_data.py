"""
创建演示数据脚本
模拟真实场景的数据
"""
import json
import os
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont
import random

def create_demo_photos():
    """创建演示用的照片文件（带元数据）"""
    photos_dir = "data/photos"
    os.makedirs(photos_dir, exist_ok=True)
    
    # 创建一些模拟照片（简单的彩色图片）
    photo_events = [
        {
            "filename": "trip_beijing_2024_01.jpg",
            "date": "2024-01-15",
            "description": "北京旅行"
        },
        {
            "filename": "trip_beijing_2024_02.jpg",
            "date": "2024-01-15",
            "description": "北京旅行"
        },
        {
            "filename": "trip_beijing_2024_03.jpg",
            "date": "2024-01-15",
            "description": "北京旅行"
        },
        {
            "filename": "birthday_2024_02.jpg",
            "date": "2024-02-14",
            "description": "情人节生日"
        },
        {
            "filename": "birthday_2024_03.jpg",
            "date": "2024-02-14",
            "description": "情人节生日"
        },
        {
            "filename": "dinner_2024_03.jpg",
            "date": "2024-03-20",
            "description": "聚餐"
        },
        {
            "filename": "dinner_2024_04.jpg",
            "date": "2024-03-20",
            "description": "聚餐"
        },
        {
            "filename": "dinner_2024_05.jpg",
            "date": "2024-03-20",
            "description": "聚餐"
        }
    ]
    
    for photo_info in photo_events:
        # 创建简单的彩色图片作为占位符
        img = Image.new('RGB', (800, 600), color=(
            random.randint(100, 255),
            random.randint(100, 255),
            random.randint(100, 255)
        ))
        draw = ImageDraw.Draw(img)
        
        # 添加文字说明
        try:
            # 尝试使用系统字体
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        except:
            font = ImageFont.load_default()
        
        text = photo_info["description"]
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        position = ((800 - text_width) // 2, (600 - text_height) // 2)
        draw.text(position, text, fill=(255, 255, 255), font=font)
        
        filepath = os.path.join(photos_dir, photo_info["filename"])
        img.save(filepath, "JPEG")
        print(f"创建照片: {filepath}")
    
    return photo_events

def create_people_albums():
    """创建人物图集"""
    albums_dir = "data/people_albums"
    os.makedirs(albums_dir, exist_ok=True)
    
    # 为女朋友创建图集
    girlfriend_dir = os.path.join(albums_dir, "小美")
    os.makedirs(girlfriend_dir, exist_ok=True)
    
    for i in range(5):
        img = Image.new('RGB', (400, 400), color=(255, 200, 200))
        draw = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 30)
        except:
            font = ImageFont.load_default()
        draw.text((100, 180), "小美", fill=(0, 0, 0), font=font)
        filepath = os.path.join(girlfriend_dir, f"photo_{i+1}.jpg")
        img.save(filepath, "JPEG")
        print(f"创建人物图集照片: {filepath}")

def create_wechat_screenshots():
    """创建微信聊天截图（模拟）"""
    screenshots_dir = "data/wechat_screenshots"
    os.makedirs(screenshots_dir, exist_ok=True)
    
    chat_screenshots = [
        {
            "filename": "chat_birthday_2024_02.jpg",
            "text": "小美: 今天是我生日哦！\n我: 生日快乐宝贝！晚上一起吃饭吧\n小美: 好呀好呀！",
            "date": "2024-02-14"
        },
        {
            "filename": "chat_trip_2024_01.jpg",
            "text": "我: 周末去北京玩吧\n小美: 好呀！我想去故宫\n我: 没问题，我来安排",
            "date": "2024-01-10"
        },
        {
            "filename": "chat_dinner_2024_03.jpg",
            "text": "张三: 周末一起聚餐吧\n我: 好的，叫上小美\n李四: 没问题",
            "date": "2024-03-18"
        }
    ]
    
    for chat_info in chat_screenshots:
        # 创建聊天截图（简单的文本图片）
        img = Image.new('RGB', (600, 800), color=(240, 240, 240))
        draw = ImageDraw.Draw(img)
        
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
        except:
            font = ImageFont.load_default()
        
        # 绘制聊天文本
        y = 50
        for line in chat_info["text"].split('\n'):
            draw.text((30, y), line, fill=(0, 0, 0), font=font)
            y += 40
        
        filepath = os.path.join(screenshots_dir, chat_info["filename"])
        img.save(filepath, "JPEG")
        print(f"创建聊天截图: {filepath}")

def create_enhanced_graph_data():
    """创建增强的图谱数据（包含女朋友场景）"""
    # 运行主程序生成基础数据
    from main import main as run_main
    
    # 然后读取并增强数据
    import config
    if os.path.exists(config.GRAPH_DATA_PATH):
        with open(config.GRAPH_DATA_PATH, 'r', encoding='utf-8') as f:
            graph_data = json.load(f)
        
        # 增强女朋友节点
        for node in graph_data['nodes']:
            if node['id'] == '13800138001' or (node.get('data', {}).get('name') == '小美'):
                node['data']['ai_impression'] = "温柔体贴，喜欢旅行和美食。性格开朗，是我们朋友圈的开心果。对生活充满热情，喜欢记录美好时刻。"
                node['data']['photo_count'] = 15
                node['data']['chat_keywords'] = ['旅行', '美食', '生日', '聚会']
                break
        
        # 添加更多关系边
        # 我与女朋友的关系
        graph_data['edges'].append({
            'source': 'me',
            'target': '13800138001',
            'type': 'relationship',
            'weight': 10,
            'label': '恋人关系'
        })
        
        # 女朋友与事件的关系
        for node in graph_data['nodes']:
            if node['type'] == 'event':
                event_desc = node.get('data', {}).get('description', '')
                if '北京' in event_desc or '旅行' in event_desc or '生日' in event_desc or '聚餐' in event_desc:
                    graph_data['edges'].append({
                        'source': '13800138001',
                        'target': node['id'],
                        'type': 'participates',
                        'weight': 5,
                        'label': '参与'
                    })
        
        # 保存增强后的数据
        with open(config.GRAPH_DATA_PATH, 'w', encoding='utf-8') as f:
            json.dump(graph_data, f, ensure_ascii=False, indent=2)
        
        print("已增强图谱数据")
        return graph_data
    
    return None

def main():
    """主函数"""
    print("正在创建演示数据...")
    
    # 创建照片
    print("\n1. 创建演示照片...")
    create_demo_photos()
    
    # 创建人物图集
    print("\n2. 创建人物图集...")
    create_people_albums()
    
    # 创建聊天截图
    print("\n3. 创建聊天截图...")
    create_wechat_screenshots()
    
    print("\n演示数据创建完成！")
    print("\n现在运行 python main.py 生成图谱数据")

if __name__ == "__main__":
    main()

