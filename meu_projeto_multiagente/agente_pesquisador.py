# meu_projeto_multiagente/agente_pesquisador.py

import os
from dotenv import load_dotenv
from langchain_openai import OpenAI
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain, LLMChain
from langchain.agents import initialize_agent, Tool

# 1. Carregar variáveis de ambiente (.env)
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

llm = OpenAI(temperature=0, openai_api_key=api_key)

# 2. Memória da Conversa
memory = ConversationBufferMemory(memory_key="historico", return_messages=True)

# 3. Prompt Template para Resumo (opcional, mas bom exemplo)
resumo_template = PromptTemplate(
    input_variables=["texto"],
    template="Resuma em uma frase clara e curta o seguinte pedido do usuário: {texto}"
)
resumo_chain = LLMChain(llm=llm, prompt=resumo_template)

# 4. Definição de Tools (ferramentas externas)
agenda = {
    "2025-09-25": ["10h", "15h", "18h"],
    "2025-09-26": ["09h", "14h"],
}

def verificar_disponibilidade(data):
    return f"Horários disponíveis em {data}: {agenda.get(data, 'Nenhum horário disponível.')}"

def confirmar_agendamento(data_horario):
    data, horario = data_horario.split()
    if data in agenda and horario in agenda[data]:
        return f"Agendamento confirmado para {data} às {horario}."
    return "Não foi possível confirmar o agendamento. Horário não encontrado."

tools = [
    Tool(
        name="Verificar Agenda",
        func=verificar_disponibilidade,
        description="Verifica horários disponíveis em uma data (formato 'YYYY-MM-DD')."
    ),
    Tool(
        name="Confirmar Agendamento",
        func=confirmar_agendamento,
        description="Confirma um agendamento passando data e horário (formato 'YYYY-MM-DD HHh')."
    )
]

# 5. Criação do Agente
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent="zero-shot-react-description",
    memory=memory,
    verbose=True
)

# 6. Interações de Exemplo
if __name__ == "__main__":
    print("\n=== Sistema de Agendamento Interativo ===\n")
    print(agent.run("Olá, meu nome é Guto."))
    print(agent.run("Quais horários estão livres em 2025-09-25?"))
    print(agent.run("Por favor, agende para 2025-09-25 15h."))
    print(agent.run("Qual é o meu nome mesmo?"))