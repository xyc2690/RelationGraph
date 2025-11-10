# 配置文件
import os

# OpenAI API配置（用于AI印象生成）
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = "gpt-3.5-turbo"

# 数据路径配置
CONTACTS_PATH = "data/contacts.json"
PHOTOS_PATH = "data/photos/"
PEOPLE_ALBUMS_PATH = "data/people_albums/"
WECHAT_SCREENSHOTS_PATH = "data/wechat_screenshots/"

# 输出路径
OUTPUT_PATH = "output/"
GRAPH_DATA_PATH = "output/graph_data.json"

# 服务器配置
HOST = "0.0.0.0"
PORT = 5000

