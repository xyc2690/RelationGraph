"""
主程序入口
"""
import json
import os
from data_extractor import DataExtractor
from ai_analyzer import GraphBuilder, AIAnalyzer
import config

def ensure_directories():
    """确保必要的目录存在"""
    directories = [
        config.PHOTOS_PATH,
        config.PEOPLE_ALBUMS_PATH,
        config.WECHAT_SCREENSHOTS_PATH,
        config.OUTPUT_PATH
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    # 确保数据目录存在
    os.makedirs(os.path.dirname(config.CONTACTS_PATH), exist_ok=True)

def main():
    """主函数"""
    print("开始处理数据...")
    
    # 确保目录存在
    ensure_directories()
    
    # 初始化提取器
    extractor = DataExtractor(config)
    
    # 提取数据
    print("正在提取数据...")
    extracted_data = extractor.extract_all()
    
    print(f"提取到 {len(extracted_data['contacts'])} 个联系人")
    print(f"提取到 {len(extracted_data['photos'])} 张照片")
    print(f"提取到 {len(extracted_data['people_albums'])} 个人物图集")
    print(f"提取到 {len(extracted_data['wechat_screenshots'])} 张聊天截图")
    
    # 初始化AI分析器
    ai_analyzer = AIAnalyzer()
    graph_builder = GraphBuilder(ai_analyzer)
    
    # 构建关系图谱
    print("正在构建关系图谱...")
    graph_data = graph_builder.build_graph(extracted_data)
    
    print(f"生成 {len(graph_data['nodes'])} 个节点")
    print(f"生成 {len(graph_data['edges'])} 条边")
    
    # 保存图谱数据
    output_path = config.GRAPH_DATA_PATH
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(graph_data, f, ensure_ascii=False, indent=2)
    
    print(f"图谱数据已保存到: {output_path}")
    print("处理完成！")

if __name__ == "__main__":
    main()

