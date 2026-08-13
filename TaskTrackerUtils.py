#!/usr/bin/env python
# coding: utf-8
"""
API below :-
•	Add, Update, and Delete tasks
•	Mark a task as in progress or done
•	List all tasks
•	List all tasks that are done
•	List all tasks that are not done
•	List all tasks that are in progress

Task Properties
Each task should have the following properties:
•	id: A unique identifier for the task
•	description: A short description of the task
•	status: The status of the task (todo, in-progress, done)
•	createdAt: The date and time when the task was created
•	updatedAt: The date and time when the task was last updated
"""

# In[1]:


import pandas as pd;
import json
import datetime
import sys
import os


# In[14]:


def listAllTask(fileName):
    print("Filename :-",fileName)
    try :
        with open(fileName,"r") as file:
            data = json.load(file)
            return data
    except:
        with open(fileName,"w") as file:
            json.dump([],file)
            print("Do data has found, creating an new task list") 
            return []


# In[3]:


def addAnTask(description,fileName) :
    data = listAllTask(fileName)
    createdat= datetime.datetime.now().strftime("%c")
    if len(data)==0 :
        new_data = {"id":1,"description":description,"status":"todo","createdAt":createdat,"updatedAt":createdat}
        data.append(new_data)
        print(f"New data has been added with task: {1}")
    else :
        data_dic =data[-1]
        new_data = {"id":data_dic.get("id")+1,"description":description,"status":"todo","createdAt":createdat,"updatedAt":createdat}
        data.append(new_data)
        print(f"New data has been added with task: {data_dic.get("id")+1}")

    with open(fileName, "w") as file:
        json.dump(data,file,indent=4)      


# In[4]:


def listTaskWithPD(filename):
    dataset = pd.read_json(filename)
    print(dataset)


# In[16]:


def updateTask(id,status,filename):
    data = listAllTask(filename)
    updatedAt= datetime.datetime.now().strftime("%c")
    if len(data)==0:
        print("Nothing to update")
        return

    task_found = False
    for x in data:
        if x["id"] == id:
            x["status"]=status
            x["updatedAt"]=updatedAt
            task_found = True

            print(f"Data has been updated")
            print(f"{'ID':<2} | {'Status':<11} | {'Created At':<24} | {'Updated At':<24} | Description")
            print("-" * 40)
            print(f"{x["id"]:<2} | {x['status']:<11} | {x['createdAt']:<11} | {x['updatedAt']:<11} | {x['description']}")

    if task_found:
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
    else:
        print(f"Task with ID {id} not found.")


# In[17]:


def deleteTask(id,filename):
    data = listAllTask(filename)
    if not data:
        print("Nothing to update")
        return

    indextoDelete=None
    for index,x in enumerate(data):
        if x["id"] == id: 
            indextoDelete=index
            break

    if indextoDelete is not None:
        del data[indextoDelete]
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
        print("Task deleted successfully.")
    else:
        print(f"Task with ID {id} not found.")      


# In[18]:


def listTaskWithStatus(status,filename):
    data = listAllTask(filename)
    list_status_data = []
    if len(data)==0:
        print("No data found for with status ",status)
    else :
       for x in data:
           if x["status"]==status:
               list_status_data.append(x)

    return list_status_data


# In[19]:


def print_data(data):
    if len(data)>0:
        print(f"{'ID':<2} | {'Status':<11} | {'Created At':<24} | {'Updated At':<24} | Description")
        print("-" * 40)
        for task in data:
            print(f"{task["id"]:<2} | {task['status']:<11} | {task['createdAt']:<11} | {task['updatedAt']:<11} | {task['description']}")


# In[20]:


def user_name():
    username= None
    if sys.platform.startswith("win"):
        username = os.environ.get("USERNAME")
    else:
        username = os.environ.get("USER")
    return username.strip()


# In[21]:


def print_help():
    print(
        """
Available Commands:
  add <description>              - Add a new task
  list                           - List all tasks
  list todo|in-progress|done     - List tasks by status
  mark-in-progress <id>          - Set task status to 'in-progress'
  mark-done <id>                 - Set task status to 'done'
  delete <id>                    - Delete task by ID
  help                           - Show this menu
  exit                           - Exit the program
"""
    )




