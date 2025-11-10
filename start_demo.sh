#!/bin/bash

echo "🚀 启动人物关系图谱演示..."
echo ""
echo "📊 图谱数据统计:"
if [ -f "output/graph_data.json" ]; then
    NODES=$(python3 -c "import json; data=json.load(open('output/graph_data.json')); print(len(data['nodes']))")
    EDGES=$(python3 -c "import json; data=json.load(open('output/graph_data.json')); print(len(data['edges']))")
    echo "   ✅ 节点数: $NODES"
    echo "   ✅ 边数: $EDGES"
else
    echo "   ⚠️  图谱数据不存在，正在生成..."
    python3 generate_demo_graph.py
fi

echo ""
echo "🌐 启动Web服务..."
echo "   访问地址: http://localhost:5000"
echo ""
echo "💡 提示:"
echo "   - 蓝色大圆点 = 我"
echo "   - 粉色大圆点 = 小美（女朋友）"
echo "   - 红色粗线 = 恋人关系"
echo "   - 点击节点查看详细信息"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

python3 app.py

