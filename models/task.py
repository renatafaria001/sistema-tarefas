from database import get_db
from datetime import datetime

class Task:
    @staticmethod
    def get_all():
        """Obter todas as tarefas"""
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, description, priority, status, 
                   created_at, updated_at
            FROM tasks
            ORDER BY 
                CASE priority
                    WHEN 'alta' THEN 1
                    WHEN 'media' THEN 2
                    WHEN 'baixa' THEN 3
                END,
                created_at DESC
        ''')
        
        tasks = []
        for row in cursor.fetchall():
            tasks.append({
                'id': row['id'],
                'title': row['title'],
                'description': row['description'],
                'priority': row['priority'],
                'status': row['status'],
                'created_at': row['created_at'],
                'updated_at': row['updated_at']
            })
        
        conn.close()
        return tasks
    
    @staticmethod
    def get_by_id(task_id):
        """Obter tarefa por ID"""
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, description, priority, status,
                   created_at, updated_at
            FROM tasks
            WHERE id = ?
        ''', (task_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'id': row['id'],
                'title': row['title'],
                'description': row['description'],
                'priority': row['priority'],
                'status': row['status'],
                'created_at': row['created_at'],
                'updated_at': row['updated_at']
            }
        return None
    
    @staticmethod
    def create(title, description='', priority='media', status='pendente'):
        """Criar nova tarefa"""
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO tasks (title, description, priority, status)
            VALUES (?, ?, ?, ?)
        ''', (title, description, priority, status))
        
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return task_id
    
    @staticmethod
    def update(task_id, title=None, description=None, priority=None, status=None):
        """Atualizar tarefa"""
        conn = get_db()
        cursor = conn.cursor()
        
        # Verificar se a tarefa existe
        cursor.execute('SELECT id FROM tasks WHERE id = ?', (task_id,))
        if not cursor.fetchone():
            conn.close()
            return False
        
        # Construir query de update dinamicamente
        updates = []
        params = []
        
        if title is not None:
            updates.append('title = ?')
            params.append(title)
        
        if description is not None:
            updates.append('description = ?')
            params.append(description)
        
        if priority is not None:
            updates.append('priority = ?')
            params.append(priority)
        
        if status is not None:
            updates.append('status = ?')
            params.append(status)
        
        if updates:
            updates.append('updated_at = CURRENT_TIMESTAMP')
            params.append(task_id)
            
            query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
            cursor.execute(query, params)
            conn.commit()
        
        conn.close()
        return True
    
    @staticmethod
    def delete(task_id):
        """Deletar tarefa"""
        conn = get_db()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        
        return deleted
    
    @staticmethod
    def toggle_status(task_id):
        """Alternar status entre pendente e concluída"""
        conn = get_db()
        cursor = conn.cursor()
        
        # Obter status atual
        cursor.execute('SELECT status FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        
        if not row:
            conn.close()
            return False
        
        current_status = row['status']
        new_status = 'concluida' if current_status == 'pendente' else 'pendente'
        
        cursor.execute('''
            UPDATE tasks 
            SET status = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (new_status, task_id))
        
        conn.commit()
        conn.close()
        
        return True
