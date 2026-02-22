# 📋 Sistema de Gerenciamento de Tarefas

Sistema completo de gerenciamento de tarefas desenvolvido com Flask (Python) no backend e HTML/CSS/JavaScript puro no frontend, utilizando SQLite como banco de dados.

## 🚀 Funcionalidades

- ✅ Criar, editar, visualizar e excluir tarefas
- 🎯 Definir prioridade (Alta, Média, Baixa)
- 📊 Acompanhar status (Pendente, Em Andamento, Concluída)
- 🔍 Filtrar tarefas por status
- 📈 Visualizar estatísticas em tempo real
- 🎨 Interface moderna e responsiva
- ⚡ Operações em tempo real via API REST

## 📁 Estrutura do Projeto

```
sistema-autenticacao/
├── app.py                 # Arquivo principal da aplicação Flask
├── database.py            # Configuração e inicialização do banco de dados
├── requirements.txt       # Dependências do projeto
├── README.md             # Este arquivo
├── models/
│   ├── __init__.py
│   └── task.py           # Modelo de dados da tarefa
├── templates/
│   └── dashboard.html    # Interface principal
└── static/
    ├── css/
    │   └── style.css     # Estilos da aplicação
    └── js/
        └── app.js        # Lógica do frontend
```

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.x**
- **Flask** - Framework web
- **SQLite** - Banco de dados
- **Flask-CORS** - Gerenciamento de CORS

### Frontend
- **HTML5**
- **CSS3** - Com design responsivo
- **JavaScript** (Vanilla) - Sem frameworks

## 📋 Pré-requisitos

- Python 3.7 ou superior
- pip (gerenciador de pacotes Python)

## 🔧 Instalação

1. **Clone ou baixe o projeto**

2. **Crie um ambiente virtual (recomendado)**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Instale as dependências**
```bash
pip install -r requirements.txt
```

## ▶️ Como Executar

1. **Inicialize o banco de dados** (primeira vez)
```bash
python database.py
```

2. **Execute a aplicação**
```bash
python app.py
```

3. **Acesse no navegador**
```
http://localhost:5000
```

## 🎯 API Endpoints

### Tarefas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/api/tasks` | Listar todas as tarefas |
| GET | `/api/tasks/<id>` | Obter tarefa específica |
| POST | `/api/tasks` | Criar nova tarefa |
| PUT | `/api/tasks/<id>` | Atualizar tarefa |
| DELETE | `/api/tasks/<id>` | Deletar tarefa |
| PATCH | `/api/tasks/<id>/toggle` | Alternar status |

### Exemplo de Request (POST)

```json
{
  "title": "Estudar Python",
  "description": "Revisar conceitos de POO",
  "priority": "alta",
  "status": "pendente"
}
```

### Exemplo de Response

```json
{
  "success": true,
  "task_id": 1,
  "message": "Tarefa criada com sucesso"
}
```

## 🎨 Funcionalidades da Interface

### Dashboard Principal
- Formulário para criar novas tarefas
- Filtros por status (Todas, Pendentes, Em Andamento, Concluídas)
- Estatísticas em tempo real
- Lista de tarefas com cards interativos

### Prioridades
- 🔴 **Alta** - Para tarefas urgentes
- 🟡 **Média** - Para tarefas normais
- 🟢 **Baixa** - Para tarefas menos urgentes

### Status
- 🔵 **Pendente** - Tarefa não iniciada
- 🟡 **Em Andamento** - Tarefa em execução
- 🟢 **Concluída** - Tarefa finalizada

## 🎯 Como Usar

1. **Criar Tarefa**
   - Preencha o título (obrigatório)
   - Adicione uma descrição (opcional)
   - Selecione a prioridade
   - Escolha o status
   - Clique em "Adicionar Tarefa"

2. **Editar Tarefa**
   - Clique no botão ✏️ no card da tarefa
   - Modifique os campos desejados
   - Clique em "Salvar"

3. **Alternar Status**
   - Clique no botão ✓ para marcar como concluída
   - Clique novamente para reverter

4. **Excluir Tarefa**
   - Clique no botão 🗑️
   - Confirme a exclusão

5. **Filtrar Tarefas**
   - Use os botões no topo (Todas, Pendentes, etc.)

## 🔒 Banco de Dados

### Estrutura da Tabela `tasks`

| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | INTEGER | Chave primária |
| title | TEXT | Título da tarefa |
| description | TEXT | Descrição detalhada |
| priority | TEXT | Prioridade (alta, media, baixa) |
| status | TEXT | Status da tarefa |
| created_at | TIMESTAMP | Data de criação |
| updated_at | TIMESTAMP | Data da última atualização |

## 🎨 Personalização

### Alterar Cores
Edite as variáveis CSS em `static/css/style.css`:

```css
:root {
    --primary-color: #4a90e2;
    --secondary-color: #50c878;
    --danger-color: #e74c3c;
    /* ... */
}
```

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'flask'"
**Solução:** Instale as dependências
```bash
pip install -r requirements.txt
```

### Erro: "database is locked"
**Solução:** Feche outras conexões com o banco de dados

### Porta 5000 já em uso
**Solução:** Altere a porta em `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 📱 Responsividade

O sistema é totalmente responsivo e funciona em:
- 💻 Desktop
- 📱 Tablets
- 📱 Smartphones

## 🚀 Melhorias Futuras

- [ ] Sistema de autenticação de usuários
- [ ] Categorias/Tags para tarefas
- [ ] Data de vencimento
- [ ] Notificações
- [ ] Anexar arquivos
- [ ] Compartilhamento de tarefas
- [ ] Modo escuro
- [ ] Exportar tarefas (PDF/Excel)

## 📝 Licença

Este projeto é livre para uso pessoal e educacional.

## 👨‍💻 Autor

Desenvolvido com ❤️ usando Flask e JavaScript

## 📞 Suporte

Se encontrar algum problema ou tiver sugestões, sinta-se à vontade para reportar!

---

**Bom gerenciamento de tarefas! 🎯**
