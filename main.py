from dotenv import load_dotenv
from openai import OpenAI
from PyPDF2 import PdfReader
import json
import os
import gradio as gr
import requests
from colorama import Fore, Style

load_dotenv(override=True)
todo= []
completed=[]

create_todos_json = {
  "name": "create_todos",
  "description": "Create multiple todo items and add them to the list",
  "parameters": {
    "type": "object",
    "properties": {
      "todoList": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "List of todo items to be created"
      }
    },
    "required": ["todoList"]
  }
}
mark_complete_json = {
    "name": "mark_complete",
    "description": "Mark a todo item as completed by its index and display the updated todo list",
    "parameters": {
      "type": "object",
      "properties": {
        "index": {
          "type": "integer",
          "description": "Index of the todo item to mark as completed (0-based index)"
        },
        "todoList": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "List of todo items"
        }
      },
      "required": ["index", "todoList"]
    }
}



tools = [{"type":"function","function":create_todos_json},{"type":"function","function":mark_complete_json}]
client_openai = OpenAI()

system_prompt = "You are a helpful assistant. You will be given a problem and you need to create a to-do list using create_todos_json to solve the same and then \
    execute each step and using mark_complete_json complete the each to do till you get the final answer"

def display_list(todo):
    for index, value in enumerate(todo):
        if(completed[index]== False):
          print(Fore.GREEN+f"Step {index+1}. {value}"+Style.RESET_ALL)
        else:
          print("\033[9m" + Fore.BLUE + f"Step {index+1}. {value}" + Style.RESET_ALL)

def create_todos(todoList):
    todo.extend(todoList)
    completed.extend([False]*len(todoList))
    print(f"Todo List: {todoList}\n")
    print(f"Todo : {todo}")
    display_list(todo)
    
def mark_complete(index,todoList):
    completed[index]=True
    display_list(todoList)



def chat(message,history):
    print(Fore.MAGENTA+"execution started",Style.RESET_ALL)
    notDone = True
    messages = [{"role":"system","content":system_prompt}] + history + [{"role":"user","content":message}]
    
    while notDone:
        response = client_openai.chat.completions.create(model="gpt-4o-mini",messages=messages,tools=tools)
        print(Fore.YELLOW+"Assistant's response: *************",Style.RESET_ALL)
        print(response.choices[0].message)
       # print(response.choices[0].message.content)
        messages.append(response.choices[0].message)
    #    import pdb; pdb.set_trace()
        if(response.choices[0].finish_reason == "tool_calls"):
            tool_call =response.choices[0].message.tool_calls
            for call in tool_call:
                    args = json.loads(call.function.arguments)
                    if call.function.name=="create_todos":
                        create_todos(**args)
                    elif call.function.name=="mark_complete":
                        mark_complete(**args)
                    messages.append({"role":"tool","content":"Called tool " + call.function.name,"tool_call_id":call.id})
        else:
              notDone=False         
      
    return response.choices[0].message.content

        
    
gr.ChatInterface(chat).launch()
    

    
