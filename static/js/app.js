// API Base URL
const API_URL = '/api';

// Estado global
let currentFilter = 'todas';
let tasks = [];

// Elementos DOM
const taskForm = document.getElementById('taskForm');
const editForm = document.getElementById('editForm');
const tasksList = document.getElementById('tasksList');
const editModal = document.getElementById('editModal');
const filterButtons = document.querySelectorAll('.filter-btn');
const notification = document.getElementById('notification');

// Inicializar aplicação
document.addEventListener('DOMContentLoaded', () => {
    loadTasks();
    setupEventListeners();
});

// Configurar event listeners
function setupEventListeners() {
    // Formulário de criar tarefa
    taskForm.addEventListener('submit', handleCreateTask);
    
    // Formulário de editar tarefa
    editForm.addEventListener('submit', handleUpdateTask);
    
    // Filtros
    filterButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            filterButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentFilter = btn.dataset.filter;
            renderTasks();
        });
    });
    
    // Modal
    document.querySelector('.close').addEventListener('click', closeModal);
    document.getElementById('cancelEdit').addEventListener('click', closeModal);
    
    window.addEventListener('click', (e) => {
        if (e.target === editModal) {
            closeModal();
        }
    });
}

// Carregar tarefas da API
async function loadTasks() {
    try {
        showLoading();
        const response = await fetch(`${API_URL}/tasks`);
        const data = await response.json();
        
        if (data.success) {
            tasks = data.tasks;
            renderTasks();
            updateStats();
        } else {
            showNotification('Erro ao carregar tarefas', 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao conectar com o servidor', 'error');
    } finally {
        hideLoading();
    }
}

// Renderizar tarefas
function renderTasks() {
    const filteredTasks = filterTasks();
    
    if (filteredTasks.length === 0) {
        tasksList.innerHTML = '<p class="empty-state">Nenhuma tarefa encontrada.</p>';
        return;
    }
    
    tasksList.innerHTML = filteredTasks.map(task => createTaskCard(task)).join('');
}

// Filtrar tarefas
function filterTasks() {
    if (currentFilter === 'todas') {
        return tasks;
    }
    return tasks.filter(task => task.status === currentFilter);
}

// Criar card de tarefa
function createTaskCard(task) {
    const date = new Date(task.created_at);
    const formattedDate = date.toLocaleDateString('pt-BR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
    
    return `
        <div class="task-card priority-${task.priority} status-${task.status}">
            <div class="task-header">
                <div>
                    <h3 class="task-title">${escapeHtml(task.title)}</h3>
                    <div class="task-badges">
                        <span class="badge badge-priority ${task.priority}">${getPriorityText(task.priority)}</span>
                        <span class="badge badge-status ${task.status}">${getStatusText(task.status)}</span>
                    </div>
                </div>
            </div>
            
            ${task.description ? `<p class="task-description">${escapeHtml(task.description)}</p>` : ''}
            
            <div class="task-meta">
                <span class="task-date">📅 ${formattedDate}</span>
                <div class="task-actions">
                    <button class="btn btn-success" onclick="toggleTaskStatus(${task.id})" title="Alternar status">
                        ${task.status === 'concluida' ? '↩️' : '✓'}
                    </button>
                    <button class="btn btn-warning" onclick="openEditModal(${task.id})" title="Editar">
                        ✏️
                    </button>
                    <button class="btn btn-danger" onclick="deleteTask(${task.id})" title="Excluir">
                        🗑️
                    </button>
                </div>
            </div>
        </div>
    `;
}

// Criar nova tarefa
async function handleCreateTask(e) {
    e.preventDefault();
    
    const formData = new FormData(taskForm);
    const taskData = {
        title: formData.get('title'),
        description: formData.get('description'),
        priority: formData.get('priority'),
        status: formData.get('status')
    };
    
    try {
        const response = await fetch(`${API_URL}/tasks`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(taskData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Tarefa criada com sucesso!', 'success');
            taskForm.reset();
            await loadTasks();
        } else {
            showNotification(data.error || 'Erro ao criar tarefa', 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao criar tarefa', 'error');
    }
}

// Abrir modal de edição
async function openEditModal(taskId) {
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`);
        const data = await response.json();
        
        if (data.success) {
            const task = data.task;
            document.getElementById('editTaskId').value = task.id;
            document.getElementById('editTitle').value = task.title;
            document.getElementById('editDescription').value = task.description || '';
            document.getElementById('editPriority').value = task.priority;
            document.getElementById('editStatus').value = task.status;
            
            editModal.style.display = 'block';
        } else {
            showNotification('Erro ao carregar tarefa', 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao carregar tarefa', 'error');
    }
}

// Fechar modal
function closeModal() {
    editModal.style.display = 'none';
    editForm.reset();
}

// Atualizar tarefa
async function handleUpdateTask(e) {
    e.preventDefault();
    
    const taskId = document.getElementById('editTaskId').value;
    const taskData = {
        title: document.getElementById('editTitle').value,
        description: document.getElementById('editDescription').value,
        priority: document.getElementById('editPriority').value,
        status: document.getElementById('editStatus').value
    };
    
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(taskData)
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Tarefa atualizada com sucesso!', 'success');
            closeModal();
            await loadTasks();
        } else {
            showNotification(data.error || 'Erro ao atualizar tarefa', 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao atualizar tarefa', 'error');
    }
}

// Alternar status da tarefa
async function toggleTaskStatus(taskId) {
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}/toggle`, {
            method: 'PATCH'
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Status atualizado!', 'success');
            await loadTasks();
        } else {
            showNotification(data.error || 'Erro ao atualizar status', 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao atualizar status', 'error');
    }
}

// Deletar tarefa
async function deleteTask(taskId) {
    if (!confirm('Tem certeza que deseja excluir esta tarefa?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Tarefa excluída com sucesso!', 'success');
            await loadTasks();
        } else {
            showNotification(data.error || 'Erro ao excluir tarefa', 'error');
        }
    } catch (error) {
        console.error('Erro:', error);
        showNotification('Erro ao excluir tarefa', 'error');
    }
}

// Atualizar estatísticas
function updateStats() {
    const total = tasks.length;
    const pending = tasks.filter(t => t.status === 'pendente').length;
    const completed = tasks.filter(t => t.status === 'concluida').length;
    
    document.getElementById('totalTasks').textContent = total;
    document.getElementById('pendingTasks').textContent = pending;
    document.getElementById('completedTasks').textContent = completed;
}

// Mostrar notificação
function showNotification(message, type = 'success') {
    notification.textContent = message;
    notification.className = `notification ${type} show`;
    
    setTimeout(() => {
        notification.classList.remove('show');
    }, 3000);
}

// Mostrar loading
function showLoading() {
    tasksList.innerHTML = '<p class="empty-state">Carregando tarefas...</p>';
}

// Esconder loading
function hideLoading() {
    // Loading é removido quando renderizamos as tarefas
}

// Utilidades
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

function getPriorityText(priority) {
    const priorities = {
        'alta': 'Alta',
        'media': 'Média',
        'baixa': 'Baixa'
    };
    return priorities[priority] || priority;
}

function getStatusText(status) {
    const statuses = {
        'pendente': 'Pendente',
        'em_andamento': 'Em Andamento',
        'concluida': 'Concluída'
    };
    return statuses[status] || status;
}
