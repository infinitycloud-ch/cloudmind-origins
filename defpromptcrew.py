read this to undersand the concept first ### Technical Documentation for Automated Workflow Generator with Troubleshooting

#### Overview

This document outlines the process of creating an automated workflow generator using Streamlit. The application allows users to generate YAML configurations, create corresponding Python files, run workflows, and manage troubleshooting by saving and comparing file states.

#### Theory and Modular Design

The system is designed with modularity in mind, allowing easy addition and management of new test cases. The application leverages the following concepts:

1. **Modular Design**: Each component (agents, tasks, tools, workflow functions) is encapsulated in separate Python files, facilitating easy maintenance and scalability.
2. **YAML Configuration**: Configurations are defined in YAML files, which are human-readable and easy to manage.
3. **Streamlit Application**: Provides a user-friendly interface for generating workflows, managing use cases, and troubleshooting.
4. **State Management**: Allows saving and comparing the states of files to ensure consistency and facilitate troubleshooting.

#### File Structure

1. **Main Streamlit Application**: main_app.py
2. **Troubleshooting Page**: troubleshooting.py
3. **YAML Generator**: generate_files_from_yaml.py
4. **Run Workflow**: run_workflow.py
5. **Module Files**:
   - agents.py
   - tasks.py
   - search_tools.py
   - workflow_function.py
   - file_io.py

#### Process Flow

1. **Generate YAML Configuration**:
   - The user enters a request in the Streamlit app.
   - The app generates a YAML configuration file based on the request.
   - The YAML file is saved to disk.

2. **Create Python Files from YAML**:
   - The YAML configuration is used to generate corresponding Python files.
   - These files include agents.py, tasks.py, search_tools.py, workflow_function.py, and file_io.py.

3. **Run the Workflow**:
   - The workflow defined in the YAML configuration is executed.
   - The results are displayed in the Streamlit app.

4. **Save and Compare File States**:
   - Users can save the current state of the files, tagging them with a timestamp.
   - Saved states are stored as JSON files.
   - Users can compare the current state of files with any previously saved state to identify differences.

#### Detailed Explanation

##### 1. Generate YAML Configuration

- **Functionality**: Generates a YAML configuration based on user input.
- **File**: main_app.py
- **Process**:
  - User enters a request (e.g., "test7").
  - The app generates YAML content based on predefined templates.
  - The YAML file is saved with a name based on the request (e.g., test7.yaml).

##### 2. Create Python Files from YAML

- **Functionality**: Converts YAML configurations into Python files.
- **File**: generate_files_from_yaml.py
- **Process**:
  - The script reads the YAML file.
  - Generates the necessary Python files (agents.py, tasks.py, etc.) in the corresponding module directory.

##### 3. Run the Workflow

- **Functionality**: Executes the workflow defined in the YAML configuration.
- **File**: run_workflow.py
- **Process**:
  - The script initializes the agents and tasks.
  - Executes the workflow process.
  - Outputs the results.

##### 4. Save and Compare File States

- **Functionality**: Saves the current state of files and allows comparison with saved states.
- **File**: troubleshooting.py
- **Process**:
  - Users can save the current state of files by tagging them.
  - Tags are stored as JSON files.
  - Users can select a tag and compare the current state with the tagged state.
  - The comparison results are displayed, highlighting any differences.

#### Implementation Details

- **Streamlit Application**: Provides an interactive UI for managing workflows.
  - **Generate Workflow**: Allows generating and executing workflows.
  - **Troubleshooting**: Provides functionality to save and compare file states.

- **YAML Configuration**: Uses predefined templates to create configurations for agents, tasks, and workflows.

- **Python Scripts**:
  - generate_files_from_yaml.py: Converts YAML configurations into Python files.
  - run_workflow.py: Executes the workflow based on the generated Python files.
  - troubleshooting.py: Manages saving and comparing file states.

#### Conclusion

The automated workflow generator with troubleshooting capability provides a robust and modular system for managing and executing workflows. By leveraging Streamlit for the user interface, YAML for configuration, and Python for execution, the system ensures flexibility, ease of use, and maintainability. The state management feature further enhances the troubleshooting process, allowing users to ensure consistency and quickly identify and resolve issues.

- main_app.py"import streamlit as st import os import yaml import shutil from datetime import datetime import json import textwrap import os import subprocess st.markdown(""" <style> body { background-color: #2f3436; /* Dark gray background */ color: #ffffff; /* White text */ font-family: 'Montserrat', sans-serif; /* Futuristic font */ } .stApp { background-color: #2f3436; /* Dark gray background */ padding: 20px; border-radius: 10px; box-shadow: 0px 0px 10px rgba(0, 0, 0, 0.2); } .stHeader { background-color: #1a1d23; /* Darker gray background */ color: #ffffff; /* White text */ padding: 10px; border-bottom: 1px solid #333333; } .stSidebar { background-color: #1a1d23; /* Darker gray background */ color: #ffffff; /* White text */ padding: 10px; border </style> """, unsafe_allow_html=True) MODULES_DIR = './modules' def scan_modules(): return [f for f in os.listdir(MODULES_DIR) if os.path.isdir(os.path.join(MODULES_DIR, f))] def delete_module(module_name): module_path = os.path.join(MODULES_DIR, module_name) try: shutil.rmtree(module_path) st.success(f"Deleted module: {module_name}") except Exception as e: st.error(f"Error deleting module: {e}") def app(): col1, col2, col3 = st.columns([2, 4, 2]) with col2: try: st.image("IC1.jpg") # replace with your image file st.title('Auto AI Box Generator') except Exception as e: st.error(f"Error loading image: {e}") st.sidebar.title('Manual Module Runner') modules = scan_modules() selected_module = st.sidebar.selectbox('Select a Module', modules) if st.sidebar.button('Delete Module'): delete_module(selected_module) def scan_modules(): """Scan for modules and update the listing.""" if os.path.exists(MODULES_DIR): modules = [f for f in os.listdir(MODULES_DIR) if os.path.isdir(os.path.join(MODULES_DIR, f))] return modules return [] def run_module(module_name): """Run the main.py file within the selected module.""" module_path = os.path.join(MODULES_DIR, module_name, 'main.py') try: result = subprocess.run(['python', module_path], capture_output=True, text=True) return result.stdout if result.returncode == 0 else result.stderr except Exception as e: return str(e) def app(): st.sidebar.title('Manual Module Runner') if st.sidebar.button('Scan for Modules'): modules = scan_modules() st.session_state['modules'] = modules if 'modules' in st.session_state: module_selector = st.sidebar.selectbox('Select a Module', st.session_state['modules']) if st.sidebar.button(f'Run {module_selector}'): output = run_module(module_selector) st.text_area("Output", output, height=300) app() # Function to tag current files def tag_current_files(module_name): base_dir = os.path.join('modules', module_name) files_to_save = ['agents.py', 'tasks.py', 'search_tools.py', 'workflow_function.py', 'file_io.py'] content = {} for file in files_to_save: file_path = os.path.join(base_dir, file) if os.path.exists(file_path): with open(file_path, 'r') as f: content[file] = f.read() timestamp = datetime.now().strftime('%Y%m%d_%H%M%S') tag_file = f'{module_name}_tag_{timestamp}.json' with open(tag_file, 'w') as f: json.dump(content, f, indent=4) st.success(f'Tagged current state of files as {tag_file}') # Function to handle YAML generation def represent_multiline_str(dumper, data): if '\n' in data: return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|') return dumper.represent_scalar('tag:yaml.org,2002:str', data) yaml.add_representer(str, represent_multiline_str) def format_workflow_function(use_case_name): return textwrap.dedent(f''' import sys import os import logging # Add the parent directory to the Python path sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))) from crewai import Crew, Process from langchain_openai import ChatOpenAI from modules.{use_case_name}.agents import {use_case_name.capitalize()}Agents from modules.{use_case_name}.tasks import {use_case_name.capitalize()}Tasks from file_io import save_markdown # Set up logging logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s') def run_{use_case_name}_workflow(): """ Run the {use_case_name} workflow. """ logging.info("Initializing agents and tasks") # Initialize the agents and tasks agents = {use_case_name.capitalize()}Agents() tasks = {use_case_name.capitalize()}Tasks() # Initialize the OpenAI GPT-4 language model logging.info("Initializing the OpenAI GPT-4 language model") OpenAIGPT4 = ChatOpenAI( model="gpt-4" ) # Instantiate the agents logging.info("Instantiating the agents") fetcher = agents.fetcher_agent() analyzer = agents.analyzer_agent() proxy = agents.proxy_agent() compiler = agents.compiler_agent() # Instantiate the tasks logging.info("Instantiating the tasks") fetch_task = tasks.fetch_task(fetcher) analyze_task = tasks.analyze_task(analyzer, [fetch_task]) compile_task = tasks.compile_task( compiler, [analyze_task], save_markdown) # Form the crew logging.info("Forming the crew") crew = Crew( agents=[fetcher, analyzer, proxy, compiler], tasks=[fetch_task, analyze_task, compile_task], process=Process.hierarchical, manager_llm=OpenAIGPT4, verbose=2 ) # Kick off the crew's work logging.info("Kicking off the crew's work") results = crew.kickoff() # Print the results logging.info("Crew Work Results:") logging.info(results) if __name__ == "__main__": logging.info("Running {use_case_name} workflow") run_{use_case_name}_workflow() ''').strip() def generate_yaml(user_prompt, use_case_name): yaml_content = { 'version': '1.0', 'description': f'Fetch and save content for {user_prompt}', 'tasks': { 'file_io': { 'description': 'Create file_io.py for handling outputs', 'content': textwrap.dedent(''' from datetime import datetime def save_markdown(task_output): today_date = datetime.now().strftime('%Y-%m-%d') filename = f"{today_date}.md" with open(filename, 'w') as file: file.write(task_output.result) print(f"Newsletter saved as {filename}") ''').strip() }, 'search_tools': { 'description': 'Create search_tools.py for internet search', 'content': textwrap.dedent(''' import json import os import requests from langchain.tools import tool class SearchTools: @tool("Search the internet") def search_internet(query): top_result_to_return = 5 url = "https://google.serper.dev/search" payload = json.dumps({"q": query, "num": top_result_to_return, "tbm": "nws"}) headers = { 'X-API-KEY': os.environ.get('SERPER_API_KEY', 'YOUR_SERPER_KEY'), 'content-type': 'application/json' } response = requests.request("POST", url, headers=headers, data=payload) if 'organic' not in response.json(): return "Sorry, I couldn't find anything about that, there could be an error with your serper api key." else: results = response.json()['organic'] string = [] for result in results[:top_result_to_return]: try: date = result.get('date', 'Date not available') string.append('\\n'.join([ f"Title: {result['title']}", f"Link: {result['link']}", f"Date: {date}", f"Snippet: {result['snippet']}", "\\n-----------------" ])) except KeyError: continue return '\\n'.join(string) ''').strip() }, f'{use_case_name}_agents': { 'description': f'Define agents for {user_prompt}', 'agents': textwrap.dedent(f''' from crewai import Agent from tools.search_tools import SearchTools class {use_case_name.capitalize()}Agents: def fetcher_agent(self): """Initialize the fetcher agent.""" return Agent( name="{use_case_name.capitalize()} Fetcher", role="Search the best information", goal="Find the best information available on the internet.", backstory="This agent is designed to fetch the best information available online.", tools=[SearchTools().search_internet] ) def analyzer_agent(self): """Initialize the analyzer agent.""" return Agent( name="{use_case_name.capitalize()} Analyzer", role="Analyze fetched data", goal="Analyze the fetched data.", backstory="This agent analyzes the fetched data to ensure its quality." ) def proxy_agent(self): """Initialize the proxy agent.""" return Agent( name="{use_case_name.capitalize()} Proxy", role="Proxy supervisor", goal="Supervise the data.", backstory="This agent supervises the data to maintain consistency." ) def compiler_agent(self): """Initialize the compiler agent.""" return Agent( name="{use_case_name.capitalize()} Compiler", role="Compile data", goal="Compile the analyzed data into a final document.", backstory="This agent compiles the analyzed data into a coherent document." ) ''').strip() }, f'{use_case_name}_tasks': { 'description': f'Define tasks for {user_prompt}', 'tasks': textwrap.dedent(f''' from crewai import Task from datetime import datetime class {use_case_name.capitalize()}Tasks: def fetch_task(self, agent): """Create the fetch task.""" return Task( description=f'Fetch the best information from {user_prompt}. The current time is {{datetime.now()}}.', agent=agent, async_execution=True, expected_output="""A list of best information from {user_prompt}, including details. Example Output: [ {{ 'item': 'Information Name', 'details': 'Some details about the information' }}, {{...}} ] """ ) def analyze_task(self, agent, context): """Create the analyze task.""" return Task( description='Analyze the data and ensure it is formatted like a technical documentation', agent=agent, async_execution=True, context=context, expected_output="""A markdown-formatted analysis of the data, removing any unnecessary text. Example Output: ## Information Name **Details:** Some details about the information """ ) def compile_task(self, agent, context, callback_function): """Create the compile task.""" return Task( description='Compile the technical documentation', agent=agent, context=context, callback_function=callback_function, expected_output="""A complete technical documentation in markdown format, with a consistent style and layout. Example Output: # Technical Documentation: - Information Name - Details: Some details about the information """ ) ''').strip() }, 'workflow_function': { 'description': f'Define workflow function for {use_case_name}', 'function': format_workflow_function(use_case_name) } } } return yaml.dump(yaml_content, default_flow_style=False, sort_keys=False, allow_unicode=True) def list_use_cases(): return [f.replace(".yaml", "") for f in os.listdir() if f.endswith(".yaml")] def delete_use_case(use_case): try: # Delete the YAML file os.remove(f"{use_case}.yaml") # Delete the corresponding module directory module_dir = f"modules/{use_case}" if os.path.exists(module_dir): shutil.rmtree(module_dir) st.success(f"Deleted use case: {use_case}") except Exception as e: st.error(f"Error deleting use case: {e}") # Streamlit app st.title('Auto AI Box Generator') # User input use_case_name = st.text_input('Enter use case name') user_prompt = st.text_input('Enter your request') # Generate YAML button if st.button('Generate Workflow'): if user_prompt and use_case_name: yaml_content = generate_yaml(user_prompt, use_case_name) # Save YAML to file yaml_file_path = f'{use_case_name}.yaml' with open(yaml_file_path, 'w') as file: file.write(yaml_content) st.success('YAML configuration generated successfully!') # Display generated YAML st.subheader('Generated YAML:') st.code(yaml_content, language='yaml') # Create Python files st.info('Creating Python files from YAML...') command = f'python3 generate_files_from_yaml.py {yaml_file_path}' st.write(f'Executing command: {command}') # Add this line for debugging os.system(command) st.success('Python files generated successfully!') # List and delete use cases st.subheader('Available Use Cases:') use_cases = list_use_cases() if use_cases: for use_case in use_cases: col1, col2 = st.columns([4, 1]) col1.write(use_case) if col2.button('Delete', key=use_case): delete_use_case(use_case) else: st.write("No use cases available.") # Run existing workflow section st.subheader('Run Autogenerate Workflow by AI Box') selected_workflow = st.selectbox('Select a workflow to run:', use_cases) if selected_workflow: if st.button('Run Selected Workflow'): st.info(f'Running the workflow for {selected_workflow}...') os.system(f'python3 run_workflow.py {selected_workflow}') st.success(f'Workflow for {selected_workflow} executed successfully!') # Troubleshooting Subpage st.sidebar.title("Troubleshooting") selected_module = st.sidebar.selectbox("Select Module", options=["Select"] + use_cases) if selected_module != "Select": if st.sidebar.button("Save Current State"): tag_current_files(selected_module) tagged_files = [f for f in os.listdir() if f.startswith(f'{selected_module}_tag_') and f.endswith('.json')] selected_tag = st.sidebar.selectbox("Select Tag", options=["Select"] + tagged_files) if selected_tag != "Select": if st.sidebar.button("Compare with Current State"): with open(selected_tag, 'r') as f: tagged_content = json.load(f) base_dir = os.path.join('modules', selected_module) mismatches = [] for file, content in tagged_content.items(): file_path = os.path.join(base_dir, file) if os.path.exists(file_path): with open(file_path, 'r') as f: current_content = f.read() if current_content != content: mismatches.append(file) if mismatches: st.sidebar.write(f"The following files do not match the original content: {', '.join(mismatches)}") else: st.sidebar.write("All files match the original content.")"

all app script

Generate_files_from_yaml.py import yaml
import os
import sys
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def create_file(filepath, content):
    """Creates a file with the given filepath and content."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as file:
            file.write(content)
        logging.info(f"File {filepath} created successfully with content.")
    except Exception as e:
        logging.error(f"Failed to create file {filepath}: {e}")

def generate_files_from_yaml(yaml_file):
    """Generates Python files from the YAML configuration file."""
    # Absolute base directory for modules
    base_dir = '/data/pages/crew_ai_box/modules'
    
    # Determine the name and directory for this configuration
    config_name = os.path.basename(yaml_file).replace(".yaml", "")
    config_dir = os.path.join(base_dir, config_name)
    
    try:
        # Load the YAML configuration
        with open(yaml_file, 'r') as file:
            config = yaml.safe_load(file)
        logging.info(f"Loaded YAML configuration from {yaml_file}")
    except Exception as e:
        logging.error(f"Failed to load YAML file {yaml_file}: {e}")
        return

    try:
        # Iterate over the tasks defined in the YAML
        for task_name, task_info in config.get('tasks', {}).items():
            # Create files based on content types defined in the YAML
            if 'content' in task_info:
                file_path = os.path.join(config_dir, f"{task_name}.py")
                create_file(file_path, task_info['content'])

            if 'agents' in task_info:
                agents_file_path = os.path.join(config_dir, 'agents.py')
                create_file(agents_file_path, task_info['agents'])
            
            if 'tasks' in task_info:
                tasks_file_path = os.path.join(config_dir, 'tasks.py')
                create_file(tasks_file_path, task_info['tasks'])
            
            if 'function' in task_info:
                workflow_file_path = os.path.join(config_dir, 'workflow_function.py')
                create_file(workflow_file_path, task_info['function'])
    except Exception as e:
        logging.error(f"Error generating files: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        logging.error("Usage: python generate_files_from_yaml.py <yaml_file>")
        sys.exit(1)
    
    yaml_file = sys.argv[1]
    if not os.path.isabs(yaml_file):
        yaml_file = os.path.join('/data/pages', yaml_file)
    
    if not os.path.exists(yaml_file):
        logging.error(f"YAML file not found: {yaml_file}")
        sys.exit(1)
    
    generate_files_from_yaml(yaml_file) file_io.py from datetime import datetime

def save_markdown(task_output):
    today_date = datetime.now().strftime('%Y-%m-%d')
    filename = f"{today_date}.md"
    with open(filename, 'w') as file:
        file.write(task_output)
    print(f"Newsletter saved as {filename}")
AI BOX.py import os
import subprocess
import yaml
import shutil
import json
from datetime import datetime
import textwrap
import streamlit as st
import sys
import io
import logging

# Create a string stream for logs and set up logging to capture everything
log_stream = io.StringIO()
logging.basicConfig(stream=log_stream, level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

# Log that the Streamlit application has started
logging.info("Streamlit application started")

# Define absolute paths for your application
BASE_DIR = '/data/pages'
MODULES_DIR = os.path.join(BASE_DIR, 'crew_ai_box/modules')

# Apply global styling for the application
st.markdown("""
    <style>
    .big-font { font-size:30px !important; font-weight: bold; }
    .stButton>button { width: 100%; height: 50px; }
    .sidebar .stButton>button { background-color: #262730; color: white; border: none; border-radius: 5px; margin-bottom: 10px; }
    .sidebar .stButton>button:hover { background-color: #0E1117; }
    </style>
    """, unsafe_allow_html=True)

# Global Styling
st.markdown("""
    <style>
    .big-font { font-size:30px !important; font-weight: bold; }
    .stButton>button { width: 100%; height: 50px; }
    .sidebar .stButton>button { background-color: #262730; color: white; border: none; border-radius: 5px; margin-bottom: 10px; }
    .sidebar .stButton>button:hover { background-color: #0E1117; }
    </style>
    """, unsafe_allow_html=True)

# Helper Functions
def tag_current_files(module_name):
    """
    Tags the current state of files for a given module.
    """
    base_dir = os.path.join(MODULES_DIR, module_name)
    files_to_save = ['agents.py', 'tasks.py', 'search_tools.py', 'workflow_function.py', 'file_io.py']
    content = {}
    for file in files_to_save:
        file_path = os.path.join(base_dir, file)
        if os.path.exists(file_path):
            with open(file_path, 'r') as f:
                content[file] = f.read()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    tag_file = os.path.join(BASE_DIR, f'{module_name}_tag_{timestamp}.json')
    with open(tag_file, 'w') as f:
        json.dump(content, f, indent=4)
    logging.info(f'Tagged current state of files as {tag_file}')

def represent_multiline_str(dumper, data):
    """
    Custom YAML representer for multiline strings.
    """
    style = '|' if '\n' in data else None
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style=style)

yaml.add_representer(str, represent_multiline_str)

def format_workflow_function(use_case_name):
    """
    Formats the workflow function as a string for the given use case name.
    """
    return textwrap.dedent(f'''
    import sys
    import os
    import logging

    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

    from crewai import Crew, Process
    from langchain_openai import ChatOpenAI
    from modules.{use_case_name}.agents import {use_case_name.capitalize()}Agents
    from modules.{use_case_name}.tasks import {use_case_name.capitalize()}Tasks
    from file_io import save_markdown

    logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

    def run_{use_case_name}_workflow():
        logging.info("Initializing agents and tasks")
        agents = {use_case_name.capitalize()}Agents()
        tasks = {use_case_name.capitalize()}Tasks()

        logging.info("Initializing the OpenAI GPT-4 language model")
        OpenAIGPT4 = ChatOpenAI(model="gpt-4")

        logging.info("Instantiating the agents")
        fetcher = agents.fetcher_agent()
        analyzer = agents.analyzer_agent()
        proxy = agents.proxy_agent()
        compiler = agents.compiler_agent()

        logging.info("Instantiating the tasks")
        fetch_task = tasks.fetch_task(fetcher)
        analyze_task = tasks.analyze_task(analyzer, [fetch_task])
        compile_task = tasks.compile_task(compiler, [analyze_task], save_markdown)

        logging.info("Forming the crew")
        crew = Crew(
            agents=[fetcher, analyzer, proxy, compiler],
            tasks=[fetch_task, analyze_task, compile_task],
            process=Process.hierarchical,
            manager_llm=OpenAIGPT4,
            verbose=2
        )

        logging.info("Kicking off the crew's work")
        results = crew.kickoff()

        logging.info("Crew Work Results:")
        logging.info(results)

    if __name__ == "__main__":
        logging.info("Running {use_case_name} workflow")
        run_{use_case_name}_workflow()
    ''').strip()

def generate_yaml(user_prompt, use_case_name):
    """
    Generates YAML configuration for the given user prompt and use case name.
    """
    yaml_content = {
        'version': '1.0',
        'description': f'Fetch and save content for {user_prompt}',
        'tasks': {
            'file_io': {
                'description': 'Create file_io.py for handling outputs',
                'content': textwrap.dedent('''
                from datetime import datetime

                def save_markdown(task_output):
                    today_date = datetime.now().strftime('%Y-%m-%d')
                    filename = f"{today_date}.md"
                    with open(filename, 'w') as file:
                        file.write(task_output.result)
                    print(f"Newsletter saved as {filename}")
                ''').strip()
            },
            'search_tools': {
                'description': 'Create search_tools.py for internet search',
                'content': textwrap.dedent('''
                import json
                import os
                import requests
                from langchain.tools import tool

                class SearchTools:
                    @tool("Search the internet")
                    def search_internet(query):
                        top_result_to_return = 5
                        url = "https://google.serper.dev/search"
                        payload = json.dumps({"q": query, "num": top_result_to_return, "tbm": "nws"})
                        headers = {
                            'X-API-KEY': os.environ.get('SERPER_API_KEY', 'YOUR_SERPER_KEY'),
                            'content-type': 'application/json'
                        }
                        response = requests.request("POST", url, headers=headers, data=payload)
                        if 'organic' not in response.json():
                            return "Sorry, I couldn't find anything about that, there could be an error with your serper api key."
                        else:
                            results = response.json()['organic']
                            string = []
                            for result in results[:top_result_to_return]:
                                try:
                                    date = result.get('date', 'Date not available')
                                    string.append('\\n'.join([
                                        f"Title: {result['title']}",
                                        f"Link: {result['link']}",
                                        f"Date: {date}",
                                        f"Snippet: {result['snippet']}",
                                        "\\n-----------------"
                                    ]))
                                except KeyError:
                                    continue
                            return '\\n'.join(string)
                ''').strip()
            },
            f'{use_case_name}_agents': {
                'description': f'Define agents for {user_prompt}',
                'agents': textwrap.dedent(f'''
                from crewai import Agent
                from tools.search_tools import SearchTools

                class {use_case_name.capitalize()}Agents:
                    def fetcher_agent(self):
                        return Agent(
                            name="{use_case_name.capitalize()} Fetcher",
                            role="Search the best information",
                            goal="Find the best information available on the internet.",
                            backstory="This agent is designed to fetch the best information available online.",
                            tools=[SearchTools().search_internet]
                        )

                    def analyzer_agent(self):
                        return Agent(
                            name="{use_case_name.capitalize()} Analyzer",
                            role="Analyze fetched data",
                            goal="Analyze the fetched data.",
                            backstory="This agent analyzes the fetched data to ensure its quality."
                        )

                    def proxy_agent(self):
                        return Agent(
                            name="{use_case_name.capitalize()} Proxy",
                            role="Proxy supervisor",
                            goal="Supervise the data.",
                            backstory="This agent supervises the data to maintain consistency."
                        )

                    def compiler_agent(self):
                        return Agent(
                            name="{use_case_name.capitalize()} Compiler",
                            role="Compile data",
                            goal="Compile the analyzed data into a final document.",
                            backstory="This agent compiles the analyzed data into a coherent document."
                        )
                ''').strip()
            },
            f'{use_case_name}_tasks': {
                'description': f'Define tasks for {user_prompt}',
                'tasks': textwrap.dedent(f'''
                from crewai import Task
                from datetime import datetime

                class {use_case_name.capitalize()}Tasks:
                    def fetch_task(self, agent):
                        return Task(
                            description=f'Fetch the best information from {user_prompt}. The current time is {{datetime.now()}}.',
                            agent=agent,
                            async_execution=True,
                            expected_output="""A list of best information from {user_prompt}, including details."""
                        )

                    def analyze_task(self, agent, context):
                        return Task(
                            description='Analyze the data and ensure it is formatted like a technical documentation',
                            agent=agent,
                            async_execution=True,
                            context=context,
                            expected_output="""A markdown-formatted analysis of the data."""
                        )

                    def compile_task(self, agent, context, callback_function):
                        return Task(
                            description='Compile the technical documentation',
                            agent=agent,
                            context=context,
                            callback_function=callback_function,
                            expected_output="""A complete technical documentation in markdown format."""
                        )
                ''').strip()
            },
            'workflow_function': {
                'description': f'Define workflow function for {use_case_name}',
                'function': format_workflow_function(use_case_name)
            }
        }
    }
    return yaml.dump(yaml_content, default_flow_style=False, sort_keys=False, allow_unicode=True)

def list_use_cases():
    """
    Lists available use cases by scanning the BASE_DIR.
    """
    return [f.replace(".yaml", "") for f in os.listdir(BASE_DIR) if f.endswith(".yaml")]

def delete_use_case(use_case):
    """
    Deletes the YAML file and associated module directory for a given use case.
    """
    try:
        os.remove(os.path.join(BASE_DIR, f"{use_case}.yaml"))
        module_dir = os.path.join(MODULES_DIR, use_case)
        if os.path.exists(module_dir):
            shutil.rmtree(module_dir)
        logging.info(f"Deleted use case: {use_case}")
    except Exception as e:
        logging.error(f"Error deleting use case: {e}")

def execute_script(script_path, args=[]):
    """
    Executes a script and returns its output or error.
    """
    command = [sys.executable, script_path] + args
    try:
        result = subprocess.run(command, capture_output=True, text=True)
        output = result.stdout
        if result.returncode != 0:
            output += f"\n\nError: {result.stderr}"
        return output
    except Exception as e:
        return str(e)

# Function to fetch current logs
def get_logs():
    return log_stream.getvalue()

# Main function of your Streamlit application
def main():
    st.title('Auto AI Box Generator')
    use_case_name = st.text_input('Enter use case name')
    user_prompt = st.text_input('Enter your request')

    # At the end or where you want to display the logs
    if st.button("Show Logs"):
        st.text_area("Log Output", log_stream.getvalue(), height=300)
    if st.button('Generate Workflow'):
        if user_prompt and use_case_name:
            yaml_content = generate_yaml(user_prompt, use_case_name)
            yaml_file_path = os.path.join(BASE_DIR, f'{use_case_name}.yaml')
            with open(yaml_file_path, 'w') as file:
                file.write(yaml_content)
            logging.info('YAML configuration generated successfully!')
            st.success('YAML configuration generated successfully!')
            st.subheader('Generated YAML:')
            st.code(yaml_content, language='yaml')
    
            # Generate Python files
            generate_files_script = os.path.join(BASE_DIR, 'crew_ai_box', 'generate_files_from_yaml.py')
            yaml_file_path = os.path.join(BASE_DIR, f'{use_case_name}.yaml')
            command = [sys.executable, generate_files_script, yaml_file_path]
            st.write('Executing command:')
            st.code(' '.join(command))
            try:
                result = subprocess.run(command, capture_output=True, text=True, check=True)
                output = result.stdout
                st.code(output, language='text')
                logging.info('Python files generated successfully!')
                st.success('Python files generated successfully!')
            except subprocess.CalledProcessError as e:
                output = f"Error: {e.stderr}"
                st.code(output, language='text')
                logging.error('Failed to generate Python files.')
                st.error('Failed to generate Python files.')
            except Exception as e:
                output = f"An unexpected error occurred: {str(e)}"
                st.code(output, language='text')
                logging.error(f'Unexpected error when generating Python files: {str(e)}')
                st.error('Failed to generate Python files due to an unexpected error.')

    st.subheader('Available Use Cases:')
    use_cases = list_use_cases()
    if use_cases:
        for use_case in use_cases:
            col1, col2 = st.columns([4, 1])
            col1.write(use_case)
            if col2.button('Delete', key=use_case):
                delete_use_case(use_case)
                st.rerun()

    else:
        st.write("No use cases available.")

def stream_output(process, output_area):
    for line in iter(process.stdout.readline, b''):
        output_area.markdown(line.decode())
    process.stdout.close()

# Run Workflow
st.subheader('Run Autogenerate Workflow by AI Box')

# Get the list of use cases
use_cases = list_use_cases()

# Always show the selectbox
selected_workflow = st.selectbox('Select a workflow to run:', [""] + use_cases)

# Only show the "Run Selected Workflow" button if a workflow is selected
if selected_workflow:
    if st.button('Run Selected Workflow'):
        logging.info(f'Running the workflow for {selected_workflow}...')
        st.info(f'Running the workflow for {selected_workflow}...')

        # Display the script content
        script_path = os.path.join(MODULES_DIR, selected_workflow, 'workflow_function.py')
        try:
            with open(script_path, 'r') as file:
                script_content = file.read()
            st.subheader("Workflow Script Content:")
            st.code(script_content, language='python')
        except Exception as e:
            st.error(f"Error reading script file: {str(e)}")
        
        # Run the workflow
        command = f'{sys.executable} {os.path.join(BASE_DIR, "crew_ai_box", "run_workflow.py")} {selected_workflow}'
        st.write(f'Executing command: {command}')
        
        try:
            process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1, universal_newlines=True)
            
            # Stream the output in real-time
            output = ""
            for line in iter(process.stdout.readline, ''):
                output += line
                st.text(line.strip())
            
            return_code = process.wait()
            
            if return_code == 0:
                logging.info(f'Workflow for {selected_workflow} executed successfully!')
                st.success(f'Workflow for {selected_workflow} executed successfully!')
            else:
                logging.error(f"Error executing workflow: {output}")
                st.error(f"Error executing workflow: {output}")
        
        except Exception as e:
            logging.error(f"An error occurred while running the workflow: {str(e)}")
            st.error(f"An error occurred while running the workflow: {str(e)}")

        # Display logs
        st.subheader("Logs")
        st.text_area("Log Output", value=get_logs(), height=300)
else:
    st.write("Please select a workflow to run.")

    st.sidebar.title("Troubleshooting")
    selected_module = st.sidebar.selectbox("Select Module", options=["Select"] + use_cases)
    if selected_module != "Select":
        if st.sidebar.button("Save Current State"):
            tag_current_files(selected_module)

        tagged_files = [f for f in os.listdir(BASE_DIR) if f.startswith(f'{selected_module}_tag_') and f.endswith('.json')]
        selected_tag = st.sidebar.selectbox("Select Tag", options=["Select"] + tagged_files)
        if selected_tag != "Select":
            if st.sidebar.button("Compare with Current State"):
                try:
                    with open(os.path.join(BASE_DIR, selected_tag), 'r') as f:
                        tagged_content = json.load(f)

                    base_dir = os.path.join(MODULES_DIR, selected_module)
                    mismatches = []
                    for file, content in tagged_content.items():
                        file_path = os.path.join(base_dir, file)
                        if os.path.exists(file_path):
                            with open(file_path, 'r') as f:
                                current_content = f.read()
                            if current_content != content:
                                mismatches.append(file)

                    if mismatches:
                        st.sidebar.warning(f"The following files do not match the original content: {', '.join(mismatches)}")
                        for file in mismatches:
                            if st.sidebar.button(f"Show diff for {file}"):
                                from difflib import unified_diff
                                file_path = os.path.join(base_dir, file)
                                with open(file_path, 'r') as f:
                                    current_content = f.read()
                                diff = unified_diff(tagged_content[file].splitlines(keepends=True),
                                                    current_content.splitlines(keepends=True),
                                                    fromfile=f'Tagged {file}',
                                                    tofile=f'Current {file}')
                                st.code(''.join(diff), language='diff')
                    else:
                        st.sidebar.success("All files match the original content.")
                except Exception as e:
                    logging.error(f"Error comparing states: {e}")
                    st.sidebar.error(f"Error comparing states: {e}")

if __name__ == "__main__":
    main()
run_workflow.py import sys
import os
import importlib
from crewai import Crew, Process
from langchain_openai import ChatOpenAI
from file_io import save_markdown

# Base directory for modules
BASE_DIR = '/data/pages/crew_ai_box/modules'

def run_generic_workflow(module_name):
    try:
        # Add the modules directory to sys.path
        sys.path.append(BASE_DIR)

        # Dynamically import agents and tasks from the specified module
        agents_module_path = f'{module_name}.agents'
        tasks_module_path = f'{module_name}.tasks'

        agents_module = importlib.import_module(agents_module_path)
        tasks_module = importlib.import_module(tasks_module_path)

        # Initialize the agents and tasks
        agents_class = getattr(agents_module, f'{module_name.capitalize()}Agents')
        tasks_class = getattr(tasks_module, f'{module_name.capitalize()}Tasks')

        agents = agents_class()
        tasks = tasks_class()

        # Initialize the OpenAI GPT-4 language model
        OpenAIGPT4 = ChatOpenAI(model="gpt-4")

        # Instantiate the agents
        fetcher = agents.fetcher_agent()
        analyzer = agents.analyzer_agent()
        proxy = agents.proxy_agent()
        compiler = agents.compiler_agent()

        # Instantiate the tasks
        fetch_task = tasks.fetch_task(fetcher)
        analyze_task = tasks.analyze_task(analyzer, [fetch_task])
        compile_task = tasks.compile_task(compiler, [analyze_task], save_markdown)

        # Form the crew
        crew = Crew(
            agents=[fetcher, analyzer, proxy, compiler],
            tasks=[fetch_task, analyze_task, compile_task],
            process=Process.hierarchical,
            manager_llm=OpenAIGPT4,
            verbose=2
        )

        # Kick off the crew's work
        results = crew.kickoff()

        # Print the results
        print("Crew Work Results:")
        print(results)

    except Exception as e:
        print(f"Error running workflow for {module_name}: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python run_workflow.py <module_name>")
        sys.exit(1)

    module_name = sys.argv[1]
    run_generic_workflow(module_name)

    technic for a second tool
    import logging
from bs4 import BeautifulSoup
import requests

# Configure logging
logging.basicConfig(level=logging.DEBUG)

Now, I have tested in Jupyter Cells this potential new tool. How can I design something that is dynamic? I want to make it quite simple, for example, from the AI Box Streamlit page. I could have a drop-down menu and select which one I want to use, the original server or the second I was showing you now, or is it possible to unify them in one file that agent can guess which one they use? This will make it even more dynamic as the LLM will make the dynamism. What do you think about this? Also, we need to test and convert my Jupyter Cells to a real tool to see if it's really working with agent and class. import logging
from bs4 import BeautifulSoup
import requests

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class SearchTools:
    def fetch_and_scrape_website(self, url):
        """
        Fetch and scrape the content of the given URL and save it as a Markdown file.

        Args:
            url (str): The URL of the website to fetch and scrape.

        Returns:
            str: A message indicating the result of the operation.
        """
        logging.debug(f"Fetching and scraping: {url}")

        try:
            # Fetch the main page
            response = requests.get(url)
            response.raise_for_status()  # Raise an exception for HTTP errors

            # Parse the content
            soup = BeautifulSoup(response.content, 'html.parser')

            # Remove unwanted elements, such as sidebars or menus
            # Example: Removing elements with the class name 'sidebar-menu'
            for sidebar in soup.select('.sidebar-menu'):
                sidebar.decompose()  # Removes the element from the DOM

            # Extract the text content after removing unwanted elements
            content = soup.get_text()

            # Save content to markdown
            filename = "scraped_content.md"
            with open(filename, 'w') as file:
                file.write(content)
            
            logging.info(f"Content successfully saved to {filename}")
            return f"Content successfully saved to {filename}"

        except requests.RequestException as e:
            logging.error(f"Request failed: {e}")
            return f"Request failed: {e}"
        except Exception as e:
            logging.error(f"An error occurred: {e}")
            return f"An error occurred: {e}"

    def test_fetch_and_scrape_website(self, url):
        """
        Wrapper method to test the fetch_and_scrape_website method.
        
        Args:
            url (str): The URL of the website to fetch and scrape.
        
        Returns:
            str: A message indicating the result of the operation.
        """
        return self.fetch_and_scrape_website(url)

# Testing the fetch_and_scrape_website method
search_tools_instance = SearchTools()
result = search_tools_instance.test_fetch_and_scrape_website("https://docs.crewai.com/core-concepts/Tools/#using-crewai-tools")
print(result)
