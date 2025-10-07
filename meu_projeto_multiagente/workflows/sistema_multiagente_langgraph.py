# meu_projeto_multiagente/workflows/sistema_multiagente_langgraph.py

import os
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI

# 1. Configuração do ambiente
load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, api_key=os.getenv("OPENAI_API_KEY"))

# 2. Definição da função (nó) que representa um "agente" ou "passo"
def resumir(state):
    texto = state["texto"]
    print("--- EXECUTANDO NÓ DE RESUMO ---")
    resumo = llm.invoke(f"Resuma em uma frase: {texto}")
    print(f"Resultado do resumo: {resumo.content}")
    return {"resumo": resumo.content}

# 3. Definição do grafo
graph = StateGraph(dict)
graph.add_node("resumo", resumir)
graph.set_entry_point("resumo")
graph.add_edge("resumo", END)

app = graph.compile()

# 4. Execução
if __name__ == "__main__":
    entrada = {"texto": "O usuário deseja marcar uma reunião amanhã às 15h com o time de vendas para discutir o novo projeto."}
    resultado = app.invoke(entrada)
    print("\n--- RESULTADO FINAL DO GRAFO ---")
    print(resultado)