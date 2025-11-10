# 使用说明

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

**注意**：某些依赖可能需要额外的系统库：
- `face-recognition` 需要 dlib，可能需要先安装系统依赖
- `pytesseract` 需要安装 Tesseract OCR

### 2. 配置数据

#### 准备联系人数据
将联系人数据保存为 `data/contacts.json`，格式如下：
```json
[
  {
    "name": "张三",
    "nickname": "三哥",
    "phone": "13800138000",
    "id_card": "",
    "email": "zhangsan@example.com"
  }
]
```

#### 准备相册图片
将照片放在 `data/photos/` 目录下

#### 准备人物图集
将每个人物的照片放在 `data/people_albums/人物名称/` 目录下

#### 准备微信聊天截图
将聊天截图放在 `data/wechat_screenshots/` 目录下

### 3. 配置AI（可选）

如果需要生成AI印象，需要配置OpenAI API密钥：

**方法1：环境变量**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

**方法2：修改 config.py**
```python
OPENAI_API_KEY = "your-api-key-here"
```

### 4. 生成图谱数据

```bash
python main.py
```

这将：
- 提取所有数据源的信息
- 进行人脸识别
- 生成AI印象（如果配置了API密钥）
- 识别事件
- 构建关系图谱
- 保存到 `output/graph_data.json`

### 5. 启动可视化服务

```bash
python app.py
```

然后在浏览器中打开：http://localhost:5000

## 功能说明

### 节点类型

1. **Person节点（人物）**
   - 蓝色大圆点：代表"我"
   - 绿色圆点：代表其他人物
   - 属性包括：姓名、昵称、手机、AI印象等

2. **Event节点（事件）**
   - 橙色圆点：代表重要事件
   - 属性包括：日期、描述等

### 交互功能

- **鼠标悬停**：显示节点基本信息
- **点击节点**：在右侧显示详细信息
- **拖拽节点**：可以移动节点位置
- **刷新图谱**：重新加载数据
- **重置视图**：恢复默认布局

## 数据流程

```
原始数据 → 数据提取 → AI分析 → 图谱构建 → 可视化
```

1. **数据提取**：从各种数据源提取信息
2. **AI分析**：生成AI印象、识别事件、分析关系
3. **图谱构建**：构建节点和边的数据结构
4. **可视化**：使用D3.js进行交互式展示

## 注意事项

1. 人脸识别功能需要较长时间处理大量图片
2. OCR识别中文需要安装中文语言包
3. 如果没有OpenAI API密钥，AI印象功能将不可用
4. 首次运行可能需要下载模型文件

## 故障排除

### 问题：face-recognition 安装失败
**解决**：需要先安装系统依赖（macOS）：
```bash
brew install cmake
pip install dlib
pip install face-recognition
```

### 问题：pytesseract 无法识别中文
**解决**：安装中文语言包：
```bash
# macOS
brew install tesseract-lang
```

### 问题：OpenAI API调用失败
**解决**：检查API密钥是否正确，网络是否可访问OpenAI服务

