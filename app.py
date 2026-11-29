tarefas = []

def listar_tarefas():
    print(f"Tarefas atuais:", tarefas)
    
def adicionar_tarefa(tarefa):
    tarefas.append(tarefa)
    print(f"Tarefa '{tarefa}' adicionada!")