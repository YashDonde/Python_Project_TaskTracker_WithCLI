#!/usr/bin/env python
# coding: utf-8

# In[6]:


import TaskTrackerUtils as TU
import sys
import os



def main():
    print("=== Task Tracker CLI ===")
    TU.print_help()
    filename   = TU.user_name()+".json"


    while True:
        user_input = input("task-cli >").strip()
        if not user_input:
            continue
        inputdata = user_input.split(maxsplit=1)
        operation = inputdata[0].strip().lower()
        args      = inputdata[1].strip() if len(inputdata) > 1 else ""
        try:
            if operation in ["quit","exit"]:
                print("GoodBye!!!")
                break
            elif operation=="add":
                TU.addAnTask(args,filename)
            elif operation=="list":
                if args in ["todo","in-progress","done"]:
                    TU.print_data(TU.listTaskWithStatus(args,filename))
                elif not args:
                    TU.print_data(TU.listAllTask(filename))
                else:
                    print("Invalid list filter. Use: todo, in-progress, or done")
            elif operation=="mark-in-progress":
                TU.updateTask(int(args),"in-progress",filename)
            elif operation=="mark-done":
                TU.updateTask(int(args),"done",filename)
            elif operation=="delete":
                TU.deleteTask(int(args),filename)
            elif operation=="help":
                TU.print_help()
            else :
                print(f"Unknown command: '{operation}'. Type 'help' for options.")
        except (KeyboardInterrupt, EOFError):
            print("Goodbye!!!")
            break;   
if __name__ == "__main__":
    main()

