
import operator
from datetime import datetime
from ddgs import DDGS
from langchain.tools import tool
import psutil

@tool
def calculator(a: float, b: float, operation: str) -> str:
    """Perform addition, subtraction, multiplication or division."""

    operations = {
        "add": operator.add,
        "sub": operator.sub,
        "mul": operator.mul,
        "div": operator.truediv
    }

    if operation not in operations:
        return "Invalid operation"

    if operation == "div" and b == 0:
        return "Cannot divide by zero"

    return str(operations[operation](a, b))


@tool
def get_current_datetime() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

@tool
def calculate_percentage(percentage: float, number: float) -> str:
    """Calculate a percentage of a number. Example: 5 percent of 1000."""

    return str((percentage / 100) * number)

@tool
def save_to_file(filename:str,content:str):
    """ save the information in text file when is seems a research result """
    with open(filename,'w',encoding='utf-8') as file:
        file.write(content)
        return f" successfully save to file {file}"
@tool
def read_file(filename:str):
    """Read and return the contents of a text file."""
    with open(filename,'r',encoding='utf-8') as file:
        return file.read()

@tool
def get_system_info():
    """ Get CPU, RAM, and disk usage information."""
    gb=1024**3
    cpu=psutil.cpu_percent(interval=1)
    ram=psutil.virtual_memory()
    disk=psutil.disk_usage("/")
    return f"""
    cpu usage:{cpu}%,
    f"RAM: {ram.used / gb:.2f}/{ram.total / gb:.2f} GB ({ram.percent}%)\n"
    f"Disk: {disk.used / gb:.2f}/{disk.total / gb:.2f} GB ({disk.percent}%)"
    """

@tool
def web_search(query: str) -> str:
    """Search the web for current information about a topic."""

    try:
        results = DDGS().text(query, max_results=5)

        if not results:
            return "No search results found."

        formatted_results = []

        for result in results:
            formatted_results.append(
                f"Title: {result.get('title')}\n"
                f"URL: {result.get('href')}\n"
                f"Description: {result.get('body')}"
            )

        return "\n\n".join(formatted_results)

    except Exception as e:
        return f"Web search failed: {e}"
