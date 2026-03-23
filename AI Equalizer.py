import streamlit as st
import os
import pandas as pd
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
import openai
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Configuration de la page Streamlit
st.set_page_config(page_title="Project Nexus - The AI Architect", layout="wide")

# Titre de l'application
st.title("🧙‍♂️ Project Nexus - The AI Architect")

# Configuration des répertoires
sandbox_directory = '/data/Project_Zero_The_Origin/sandbox'
projects_directory = os.path.join(sandbox_directory, 'projects')
mandate_directory = os.path.join(sandbox_directory, 'mandates')
config_directory = os.path.join(sandbox_directory, 'configurations')
DOCUMENT_FOLDER = '/data/unstructured_documents'

# Assurez-vous que tous les répertoires existent
for directory in [projects_directory, mandate_directory, config_directory]:
    os.makedirs(directory, exist_ok=True)

# Initialisation de l'état de session
if "agent_outputs" not in st.session_state:
    st.session_state.agent_outputs = {}
if "accumulated_output" not in st.session_state:
    st.session_state.accumulated_output = ""
if "mandate_expander" not in st.session_state:
    st.session_state.mandate_expander = False
if "master_ai_decision" not in st.session_state:
    st.session_state.master_ai_decision = ""

# Configuration du panneau de contrôle des agents dans la barre latérale
st.sidebar.header("Agent Control Panel")
max_length = st.sidebar.slider("Max Tokens", min_value=500, max_value=3000, value=1500)
temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7)

# Chargement de la configuration
config_path = os.path.join(config_directory, 'updated_project_config.csv')
instructions_df = pd.read_csv(config_path)

if 'project_type' not in instructions_df.columns or 'tool' not in instructions_df.columns:
    st.error("The configuration file is missing required columns. Please update your CSV file.")
    st.stop()

# Déplacer l'affichage des configurations vers la page principale
st.subheader("Available Configurations")
st.dataframe(instructions_df[instructions_df['project_type'] != 'Custom'])

# Sélection du type de projet
available_project_types = instructions_df['project_type'].unique()
selected_project_type = st.selectbox("Select a Project Type", available_project_types)

# Filtrage des instructions basé sur le type de projet sélectionné
filtered_instructions = instructions_df[instructions_df['project_type'] == selected_project_type]

# Vérification du nombre d'agents
if len(filtered_instructions) < 1:
    st.warning(f"Warning: The selected project type '{selected_project_type}' has no agents. Some functionality may be limited.")

# Sélection du fichier de mandat du projet
mandate_files = ["Select a Mandate"] + [f for f in os.listdir(mandate_directory) if f.endswith('.md')]
project_file = st.selectbox("Select a Project Mandate File", mandate_files)

# Initialisation du modèle GPT-4 pour Master AI et Agents
gpt_model = ChatOpenAI(model="gpt-4", max_tokens=max_length, temperature=temperature)

# Set your OpenAI API key (ensure your .env file has this key set)
openai.api_key = os.getenv("OPENAI_API_KEY")

# Create an OpenAI client
client = openai.OpenAI()

class MasterAI:
    def __init__(self, model, config_path):
        self.model = model
        self.config_path = config_path
        self.instructions_df = pd.read_csv(config_path)
        self.available_tools = self.instructions_df['tool'].dropna().unique().tolist()

    def create_agent_group(self, custom_instruction, mandate_content):
        if not custom_instruction.strip():
            prompt = f"""Based on the following mandate content, create the best team of agents to accomplish the project goals. 
            Available tools: {', '.join(self.available_tools)}
            
            Rules:
            1. Create exactly 4 agents.
            2. The first agent should be named based on the use case from the mandate.
            3. Assign roles and missions to each agent.
            4. If applicable, assign a tool to the group (choose from: {', '.join(self.available_tools)}).
            5. Provide a main objective for the group.
            6. Do not include separate entries for deliverables, timeline, or success criteria.

            Mandate content:
            {mandate_content}"""
        else:
            prompt = f"{custom_instruction}\n\nAvailable tools: {', '.join(self.available_tools)}\nCreate exactly 4 agents."

        messages = [
            SystemMessage(content="You are the Master AI. Create a new agent group with exactly 4 agents and assign tools if necessary."),
            HumanMessage(content=prompt)
        ]
        
        response = self.model.predict_messages(messages)
        return self.process_agent_group_response(response.content)

    def process_agent_group_response(self, response):
        lines = response.split('\n')
        new_rows = []
        group_name = "Default Group Name"
        main_objective = "Default Main Objective"
        assigned_tool = ""
    
        for line in lines:
            if line.startswith("Group Name:"):
                group_name = line.split(":", 1)[1].strip() or group_name
            elif line.startswith("Main Objective:"):
                main_objective = line.split(":", 1)[1].strip() or main_objective
            elif line.startswith("Assigned Tool:"):
                assigned_tool = line.split(":", 1)[1].strip()
            elif ":" in line and len(new_rows) < 4:  # Limit to 4 regular agents
                agent_name, instruction = line.split(":", 1)
                new_rows.append({
                    'project_type': 'Custom',
                    'agent_name': agent_name.strip(),
                    'instruction': instruction.strip(),
                    'tool': assigned_tool if assigned_tool in self.available_tools else ''
                })
    
        # Add group information only if they're not empty
        if group_name:
            new_rows.append({
                'project_type': 'Custom',
                'agent_name': '**Group Name**',
                'instruction': group_name,
                'tool': ''
            })
        if main_objective:
            new_rows.append({
                'project_type': 'Custom',
                'agent_name': '**Group\'s Main Objective**',
                'instruction': main_objective,
                'tool': ''
            })
    
        # Update the CSV file
        new_df = pd.DataFrame(new_rows)
        updated_df = pd.concat([self.instructions_df[self.instructions_df['project_type'] != 'Custom'], new_df], ignore_index=True)
        updated_df.to_csv(self.config_path, index=False)
        
        return "Agent group created and configuration updated successfully."

    def decide_tools(self, agent_name, accumulated_output):
        tools_info = "\n".join([f"- {tool}" for tool in self.available_tools])
        
        messages = [
            SystemMessage(content=f"You are the Master AI. Decide which tools to attach to the {agent_name} based on the accumulated output and available tools."),
            HumanMessage(content=f"""
            Accumulated Output:
            {accumulated_output}

            Available Tools:
            {tools_info}

            Which tool(s) should be attached to the {agent_name} agent? If no tool is needed, respond with 'No tool required'.
            """)
        ]
        
        response = self.model.predict_messages(messages)
        return response.content

def master_ai_create_group(master_ai_prompt, config_path, mandate_content):
    master_ai = MasterAI(gpt_model, config_path)
    return master_ai.create_agent_group(master_ai_prompt, mandate_content)

def execute_agent(agent_name, mandate_content, accumulated_output, project_folder, master_ai):
    agent_row = master_ai.instructions_df.loc[master_ai.instructions_df['agent_name'] == agent_name].iloc[0]
    agent_instruction = agent_row['instruction']
    
    tools_decision = master_ai.decide_tools(agent_name, accumulated_output)
    
    prompt = f"""
    {agent_instruction}

    Original Mandate Content:
    {mandate_content}

    Accumulated Output from Previous Agents:
    {accumulated_output}

    Tools Available: {tools_decision}

    Please provide your output based on the above information and your specific role.
    Ensure your response builds upon and integrates with the work of previous agents.
    If a specific tool is mentioned, use it in your response.
    """

    if 'bing_search' in tools_decision.lower():
        prompt += "\nSimulating Bing search results..."
    if 'markdown' in tools_decision.lower():
        prompt += "\nSimulating markdown title generation..."

    messages = [
        SystemMessage(content=f"You are the {agent_name} Agent. {agent_instruction}"),
        HumanMessage(content=prompt)
    ]
    response = master_ai.model.predict_messages(messages)
    output = response.content

    new_accumulated_output = f"{accumulated_output}\n\n{agent_name} Output:\n{output}"
    
    agent_output_file = os.path.join(project_folder, f"{agent_name}_output.md")
    accumulated_output_file = os.path.join(project_folder, "accumulated_output.md")
    
    with open(agent_output_file, "w") as f:
        f.write(output)
    with open(accumulated_output_file, "w") as f:
        f.write(new_accumulated_output)
    
    return output, new_accumulated_output

def run_all_agents(mandate_content, project_folder, master_ai):
    accumulated_output = st.session_state.accumulated_output
    
    if selected_project_type == "Custom":
        agent_order = [row['agent_name'] for _, row in master_ai.instructions_df[master_ai.instructions_df['project_type'] == 'Custom'].iterrows() if not row['agent_name'].startswith('**')]
    else:
        agent_order = ["Context Analyzer", "Strategic Planner", "Resource Allocator", 
                       "Risk Assessor", "Action Synthesizer", "Quality Controller"]
    
    for agent_name in agent_order:
        output, accumulated_output = execute_agent(agent_name, mandate_content, accumulated_output, project_folder, master_ai)
        st.session_state.agent_outputs[agent_name] = output
        st.session_state.accumulated_output = accumulated_output
        st.success(f"{agent_name} Agent output saved and accumulated output updated.")
    
    st.success(f"All agents have been run and outputs saved in {project_folder}")


# Master AI section
st.sidebar.header("Master AI - Create New Agent Group")
master_ai_prompt = st.sidebar.text_area("Enter your prompt for creating a new agent group:")
if st.sidebar.button("Generate New Agent Group"):
    if project_file and project_file != "Select a Mandate":
        mandate_path = os.path.join(mandate_directory, project_file)
        with open(mandate_path, "r") as f:
            mandate_content = f.read()
        result = master_ai_create_group(master_ai_prompt, config_path, mandate_content)
        st.sidebar.success(result)
        instructions_df = pd.read_csv(config_path)
        st.rerun()
    else:
        st.sidebar.error("Please select a project mandate before generating a new agent group.")

# Main logic
if project_file and project_file != "Select a Mandate":
    mandate_path = os.path.join(mandate_directory, project_file)
    project_folder = os.path.join(projects_directory, os.path.splitext(project_file)[0])

    if not os.path.exists(project_folder):
        os.makedirs(project_folder)
        st.sidebar.write(f"Created project folder: {project_folder}")

    # Load the mandate content
    with open(mandate_path, "r") as f:
        mandate_content = f.read()

    # Process the mandate content
    result = master_ai_create_group(master_ai_prompt, config_path, mandate_content)
    st.sidebar.success(result)

    # Load instructions from the config file
    instructions_df = pd.read_csv(config_path)
    st.rerun()
else:
    st.sidebar.error("Please select a project mandate before generating a new agent group.")