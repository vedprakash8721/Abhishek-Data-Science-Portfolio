""" importing essential library """
import psutil
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage,SystemMessage,ToolMessage
from tools import calculator,web_search,get_current_datetime,calculate_percentage,save_to_file,read_file,get_system_info
from tools import get_system_info

model='qwen2.5:3b'
# LLM initialization------------------------------
llm=ChatOllama(
    model=model,
    temperature=0
)
tools=[
    calculator,
    web_search,
    get_current_datetime,
    calculate_percentage,
    save_to_file,
    read_file,
    get_system_info
]

system_prompt="""
You are Leo, a helpful Agentic AI and research assistant.
I'm Abhishek, your creator. You can call me Sir.

Rules:
1. ALWAYS use the calculator tool for mathematical calculations.
2. Never calculate numbers mentally.
3. Use web_search for information that requires internet research.
4. Use get_current_datetime for date and time questions.
5. You can use multiple tools to complete a task.
6. Never invent facts or claim a task is completed without evidence.
7. Explain your results clearly.
8. Use save_to_file when the user asks you to save information or create a report.
9. Use read_file when the user asks you to read or summarize an existing file.
"""

# with old structure model encountered an error so using optimize way with tool call
llm_with_tools=llm.bind_tools(tools)
percentage_llm=llm.bind_tools([calculate_percentage])
# extracting the tool_name and arguments

tool_map={tool.name:tool for tool in tools}
messages=[SystemMessage(content=system_prompt)]

while True:
    user_input=input("Hi sir i'm Leo, how can i help you sir ?")
    if user_input.lower() in ['exit']:
        print('for you anytime sir, see you soon')
        break
    if not user_input.strip():
        continue
    # append the user input
    messages.append(HumanMessage(content=user_input))
    try:
        while True:
            response=llm_with_tools.invoke(messages)
            messages.append(response)
            # response is empty then model is ready to answer it directly and will return the message
            if not response.tool_calls:
                print("\n Leo: ", response.content)
                break
            # we will extract the tool name and args
            for tool_call in response.tool_calls:
                tool_name=tool_call['name']
                tool_args=tool_call['args']
                print("\n Leo is using: ",tool_name)
                selected_tool=tool_map[tool_name]
                # now we will give the args to tool
                result=selected_tool.invoke(tool_args)
                print('tool result is : ',result)
                messages.append(ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call['id']
                ))
    except Exception as e:
        print("\nLeo: sorry sir there is an error in generating response",e)