"""
Flask Web应用
提供可视化界面
"""
from flask import Flask, render_template, jsonify
from flask_cors import CORS
import json
import os
import config

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    """主页面"""
    return render_template('index.html')

@app.route('/api/graph')
def get_graph():
    """获取图谱数据API"""
    try:
        if os.path.exists(config.GRAPH_DATA_PATH):
            with open(config.GRAPH_DATA_PATH, 'r', encoding='utf-8') as f:
                graph_data = json.load(f)
            return jsonify(graph_data)
        else:
            return jsonify({
                'nodes': [],
                'edges': [],
                'message': '图谱数据不存在，请先运行 main.py 生成数据'
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/node/<node_id>')
def get_node_details(node_id):
    """获取节点详细信息"""
    try:
        if os.path.exists(config.GRAPH_DATA_PATH):
            with open(config.GRAPH_DATA_PATH, 'r', encoding='utf-8') as f:
                graph_data = json.load(f)
            
            for node in graph_data.get('nodes', []):
                if node['id'] == node_id:
                    return jsonify(node)
            
            return jsonify({'error': '节点不存在'}), 404
        else:
            return jsonify({'error': '图谱数据不存在'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host=config.HOST, port=config.PORT, debug=True)

