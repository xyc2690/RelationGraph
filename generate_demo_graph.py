"""
生成演示图谱数据
直接创建包含女朋友场景的完整图谱
"""
import json
import os
from datetime import datetime
import config

def generate_demo_graph():
    """生成演示图谱数据"""
    
    # 创建节点
    nodes = [
        # 我
        {
            'id': 'me',
            'type': 'person',
            'label': '我',
            'data': {
                'id': 'me',
                'type': 'person',
                'name': '我',
                'nickname': '我',
                'phone': '',
                'id_card': '',
                'email': '',
                'photo_count': 20,
                'chat_keywords': ['旅行', '美食', '聚会'],
                'ai_impression': '这是您本人'
            }
        },
        # 女朋友 - 小美
        {
            'id': '13800138001',
            'type': 'person',
            'label': '小美',
            'data': {
                'id': '13800138001',
                'type': 'person',
                'name': '小美',
                'nickname': '宝贝',
                'phone': '13800138001',
                'id_card': '',
                'email': 'xiaomei@example.com',
                'photo_count': 15,
                'chat_keywords': ['旅行', '美食', '生日', '聚会', '开心'],
                'ai_impression': '温柔体贴，喜欢旅行和美食。性格开朗，是我们朋友圈的开心果。对生活充满热情，喜欢记录美好时刻。经常一起旅行和聚餐，关系非常亲密。'
            }
        },
        # 朋友 - 张三
        {
            'id': '13800138000',
            'type': 'person',
            'label': '张三',
            'data': {
                'id': '13800138000',
                'type': 'person',
                'name': '张三',
                'nickname': '三哥',
                'phone': '13800138000',
                'id_card': '',
                'email': 'zhangsan@example.com',
                'photo_count': 3,
                'chat_keywords': ['聚餐', '聚会'],
                'ai_impression': '暂无AI印象（需要配置OpenAI API密钥）'
            }
        },
        # 朋友 - 李四
        {
            'id': '13900139000',
            'type': 'person',
            'label': '李四',
            'data': {
                'id': '13900139000',
                'type': 'person',
                'name': '李四',
                'nickname': '小李',
                'phone': '13900139000',
                'id_card': '',
                'email': 'lisi@example.com',
                'photo_count': 2,
                'chat_keywords': ['聚餐'],
                'ai_impression': '暂无AI印象（需要配置OpenAI API密钥）'
            }
        },
        # 朋友 - 王五
        {
            'id': '13700137000',
            'type': 'person',
            'label': '王五',
            'data': {
                'id': '13700137000',
                'type': 'person',
                'name': '王五',
                'nickname': '老王',
                'phone': '13700137000',
                'id_card': '',
                'email': '',
                'photo_count': 1,
                'chat_keywords': [],
                'ai_impression': '暂无AI印象（需要配置OpenAI API密钥）'
            }
        },
        # 事件 - 北京旅行
        {
            'id': 'event_0',
            'type': 'event',
            'label': '2024-01-15 北京旅行',
            'data': {
                'id': 'event_0',
                'type': 'event',
                'type': 'photo_event',
                'date': '2024-01-15',
                'description': '2024-01-15的重要时刻（3张照片）',
                'photos': [
                    'data/photos/trip_beijing_2024_01.jpg',
                    'data/photos/trip_beijing_2024_02.jpg',
                    'data/photos/trip_beijing_2024_03.jpg'
                ],
                'participants': ['me', '13800138001']
            }
        },
        # 事件 - 情人节生日
        {
            'id': 'event_1',
            'type': 'event',
            'label': '2024-02-14 情人节生日',
            'data': {
                'id': 'event_1',
                'type': 'event',
                'type': 'photo_event',
                'date': '2024-02-14',
                'description': '2024-02-14的重要时刻（2张照片）',
                'photos': [
                    'data/photos/birthday_2024_02.jpg',
                    'data/photos/birthday_2024_03.jpg'
                ],
                'participants': ['me', '13800138001']
            }
        },
        # 事件 - 聚餐
        {
            'id': 'event_2',
            'type': 'event',
            'label': '2024-03-20 朋友聚餐',
            'data': {
                'id': 'event_2',
                'type': 'event',
                'type': 'photo_event',
                'date': '2024-03-20',
                'description': '2024-03-20的重要时刻（3张照片）',
                'photos': [
                    'data/photos/dinner_2024_03.jpg',
                    'data/photos/dinner_2024_04.jpg',
                    'data/photos/dinner_2024_05.jpg'
                ],
                'participants': ['me', '13800138001', '13800138000', '13900139000']
            }
        },
        # 事件 - 聊天中提到生日
        {
            'id': 'event_3',
            'type': 'event',
            'label': '聊天中提到：生日',
            'data': {
                'id': 'event_3',
                'type': 'event',
                'type': 'chat_event',
                'date': '2024-02-14',
                'description': '聊天中提到：生日',
                'source': 'data/wechat_screenshots/chat_birthday_2024_02.jpg',
                'participants': ['me', '13800138001']
            }
        },
        # 事件 - 聊天中提到旅行
        {
            'id': 'event_4',
            'type': 'event',
            'label': '聊天中提到：旅行',
            'data': {
                'id': 'event_4',
                'type': 'event',
                'type': 'chat_event',
                'date': '2024-01-10',
                'description': '聊天中提到：旅行',
                'source': 'data/wechat_screenshots/chat_trip_2024_01.jpg',
                'participants': ['me', '13800138001']
            }
        }
    ]
    
    # 创建边（关系）
    edges = [
        # 我与女朋友的关系（最重要）
        {
            'source': 'me',
            'target': '13800138001',
            'type': 'relationship',
            'weight': 10,
            'label': '恋人关系'
        },
        # 我与事件的关系
        {
            'source': 'me',
            'target': 'event_0',
            'type': 'participates',
            'weight': 5,
            'label': '参与'
        },
        {
            'source': 'me',
            'target': 'event_1',
            'type': 'participates',
            'weight': 5,
            'label': '参与'
        },
        {
            'source': 'me',
            'target': 'event_2',
            'type': 'participates',
            'weight': 5,
            'label': '参与'
        },
        {
            'source': 'me',
            'target': 'event_3',
            'type': 'participates',
            'weight': 3,
            'label': '参与'
        },
        {
            'source': 'me',
            'target': 'event_4',
            'type': 'participates',
            'weight': 3,
            'label': '参与'
        },
        # 女朋友与事件的关系
        {
            'source': '13800138001',
            'target': 'event_0',
            'type': 'participates',
            'weight': 5,
            'label': '参与'
        },
        {
            'source': '13800138001',
            'target': 'event_1',
            'type': 'participates',
            'weight': 5,
            'label': '参与'
        },
        {
            'source': '13800138001',
            'target': 'event_2',
            'type': 'participates',
            'weight': 5,
            'label': '参与'
        },
        {
            'source': '13800138001',
            'target': 'event_3',
            'type': 'participates',
            'weight': 3,
            'label': '参与'
        },
        {
            'source': '13800138001',
            'target': 'event_4',
            'type': 'participates',
            'weight': 3,
            'label': '参与'
        },
        # 朋友与聚餐事件的关系
        {
            'source': '13800138000',
            'target': 'event_2',
            'type': 'participates',
            'weight': 3,
            'label': '参与'
        },
        {
            'source': '13900139000',
            'target': 'event_2',
            'type': 'participates',
            'weight': 3,
            'label': '参与'
        },
        # 朋友之间的关系（通过共同事件）
        {
            'source': '13800138000',
            'target': '13900139000',
            'type': 'co_event',
            'weight': 1,
            'label': '共同参与1个事件'
        },
        {
            'source': 'me',
            'target': '13800138000',
            'type': 'co_event',
            'weight': 1,
            'label': '共同参与1个事件'
        },
        {
            'source': 'me',
            'target': '13900139000',
            'type': 'co_event',
            'weight': 1,
            'label': '共同参与1个事件'
        },
        {
            'source': '13800138001',
            'target': '13800138000',
            'type': 'co_event',
            'weight': 1,
            'label': '共同参与1个事件'
        },
        {
            'source': '13800138001',
            'target': '13900139000',
            'type': 'co_event',
            'weight': 1,
            'label': '共同参与1个事件'
        }
    ]
    
    graph_data = {
        'nodes': nodes,
        'edges': edges
    }
    
    # 保存图谱数据
    os.makedirs(os.path.dirname(config.GRAPH_DATA_PATH), exist_ok=True)
    with open(config.GRAPH_DATA_PATH, 'w', encoding='utf-8') as f:
        json.dump(graph_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 演示图谱数据已生成！")
    print(f"📊 节点数量: {len(nodes)}")
    print(f"🔗 边数量: {len(edges)}")
    print(f"💾 保存位置: {config.GRAPH_DATA_PATH}")
    print("\n节点详情:")
    print("  👤 人物节点:")
    for node in nodes:
        if node['type'] == 'person':
            print(f"    - {node['label']} ({node['id']})")
    print("  📅 事件节点:")
    for node in nodes:
        if node['type'] == 'event':
            print(f"    - {node['label']}")
    print("\n关系详情:")
    print("  💑 我与小美: 恋人关系 (权重: 10)")
    print("  🎉 共同参与事件: 北京旅行、情人节生日、朋友聚餐等")
    print("\n🚀 现在可以运行 python app.py 启动可视化服务！")

if __name__ == "__main__":
    generate_demo_graph()

