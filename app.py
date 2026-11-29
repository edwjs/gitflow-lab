VERSAO="1.0.0"
tarefas = []

def listar_tarefas():
    print(f"Tarefas atuais:", tarefas)
    
def adicionar_tarefa(tarefa):
    tarefas.append(tarefa)
    print(f"Tarefa '{tarefa}' adicionada!")
    
def remover_tarefa(tarefa):
    if tarefa in tarefas:
        tarefas.remove(tarefa)
        print(f"Tarefas '{tarefa}' removida!")

