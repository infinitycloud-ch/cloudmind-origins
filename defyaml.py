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
from bs4 import BeautifulSoup
import logging
from langchain.tools import tool

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class SearchTools:
    @tool("Search the internet")
    def search_internet(query):
        """
        Search the internet using a specified query and return the top results.

        Args:
            query (str): The search query.

        Returns:
            str: A message with the search results.
        """
        logging.debug(f"Searching the internet for: {query}")

        top_result_to_return = 5
        url = "https://google.serper.dev/search"
        payload = json.dumps({"q": query, "num": top_result_to_return, "tbm": "nws"})
        headers = {
            'X-API-KEY': os.environ['SERPER_API_KEY'],
            'content-type': 'application/json'
        }

        try:
            response = requests.post(url, headers=headers, data=payload)
            response.raise_for_status()  # Raise an exception for HTTP errors

            if 'organic' not in response.json():
                return "Sorry, I couldn't find anything about that, there could be an error with your Serper API key."
            else:
                results = response.json()['organic']
                string = []
                for result in results[:top_result_to_return]:
                    try:
                        date = result.get('date', 'Date not available')
                        string.append('\n'.join([
                            f"Title: {result['title']}",
                            f"Link: {result['link']}",
                            f"Date: {date}",
                            f"Snippet: {result['snippet']}",
                            "\n-----------------"
                        ]))
                    except KeyError:
                        continue
                return '\n'.join(string)

        except requests.RequestException as e:
            logging.error(f"Request failed: {e}")
            return f"Request failed: {e}"
        except Exception as e:
            logging.error(f"An error occurred: {e}")
            return f"An error occurred: {e}"

    def fetch_and_scrape_website(url):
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

    def execute(input_data):
        """
        Execute the appropriate tool based on the input data.

        Args:
            input_data (str): The URL or query for the operation.

        Returns:
            str: The result of the tool execution.
        """
        if input_data.startswith("http://") or input_data.startswith("https://"):
            return SearchTools.fetch_and_scrape_website(input_data)
        else:
            return SearchTools.search_internet(input_data)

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