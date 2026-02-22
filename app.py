from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from models.task import Task
from database import init_db, get_db
import os

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = 'sua-chave-secreta-aqui'

# Inicializar banco de dados
init_db()

# Rotas da API
@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Obter todas as tarefas"""
    try:
        tasks = Task.get_all()
        return jsonify({
            'success': True,
            'tasks': tasks
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Criar nova tarefa"""
    try:
        data = request.get_json()
        
        if not data.get('title'):
            return jsonify({
                'success': False,
                'error': 'Título é obrigatório'
            }), 400
        
        task_id = Task.create(
            title=data['title'],
            description=data.get('description', ''),
            priority=data.get('priority', 'media'),
            status=data.get('status', 'pendente')
        )
        
        return jsonify({
            'success': True,
            'task_id': task_id,
            'message': 'Tarefa criada com sucesso'
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Obter tarefa específica"""
    try:
        task = Task.get_by_id(task_id)
        if task:
            return jsonify({
                'success': True,
                'task': task
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Tarefa não encontrada'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Atualizar tarefa"""
    try:
        data = request.get_json()
        
        success = Task.update(
            task_id=task_id,
            title=data.get('title'),
            description=data.get('description'),
            priority=data.get('priority'),
            status=data.get('status')
        )
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Tarefa atualizada com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Tarefa não encontrada'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Deletar tarefa"""
    try:
        success = Task.delete(task_id)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Tarefa deletada com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Tarefa não encontrada'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/tasks/<int:task_id>/toggle', methods=['PATCH'])
def toggle_task_status(task_id):
    """Alternar status da tarefa entre pendente e concluída"""
    try:
        success = Task.toggle_status(task_id)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Status atualizado com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Tarefa não encontrada'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
