import json
import os

def error(msg):
    print(f"[ERROR] {msg}")

def success(msg):
    print(f"[OK] {msg}")

def info(msg):
    print(f"[INFO] {msg}")

def load_task():
    if os.path.exists("tasks.json"):
        with open("tasks.json","r") as f:
            return json.load(f)
    else:
        return []

def save_task(tasks):
    with open("tasks.json","w") as f:
        json.dump(tasks,f,indent = 4)

tasks = load_task()

def add_task():
    description = input("Enter the task: ")
    while True:
        priority = (input("Rank them based on priority(1-3): "))
        if not priority.isdigit():
            error("INVALID INPUT!! CHOOSE BETWEEN(1-3)")
            continue

        priority = int(priority)
        if 1<= priority <= 3:
            break      
    due = input("Enter the due date: ")
    done = False

    new_tasks = {"description" : description, "priority" : priority , "due" : due , "done" : done}
    tasks.append(new_tasks)
    save_task(tasks)

def view_task():
    if not tasks:
            info("|------EMPTY LIST------|")
            return
    
    for i, t in enumerate(tasks, 1):  
            status = "YES" if t['done'] else "NO"
            info(f"{i}: \n| Description: {t['description']} \n| Priority: {t['priority']} \n| Due: {t['due']} \n| Completion Status: {status}\n")

def delete_task():
    if not tasks:
        info("NO TASK TO DELETE!!")
        return
    
    while True:
        taskNumber = (input("Enter the task number: "))
        if not taskNumber.isdigit():
            error("PLEASE ENTER A VALID NUMBER!!")
            continue
        taskNumber = int(taskNumber) - 1

        if 0 <= taskNumber < len(tasks):
            del tasks[taskNumber]
            save_task(tasks)
            success("TASK DELETED")
            break
        else:
            info("TASK DOESN'T EXIST!!")

def update_task():
    if not tasks:
        info("NO TASK TO UPDATE")
        return
    
    while True:
        taskNumber = input("Enter the task number: ")
        if not taskNumber.isdigit():
            error("PLEASE ENTER A VALID NUMBER!!")
            continue
        taskNumber = int(taskNumber) - 1

        if 0 <= taskNumber < len(tasks):
            task = tasks[taskNumber]
            desc = input(f"Description : [{task['description']}]")
            if desc:
                task["description"] = desc

            while True:
                prio = (input(f"Priority : [{task['priority']}]"))
                if prio.isdigit() and 1 <= int(prio) <= 3:
                    task["priority"] = int(prio)
                    break
                elif prio == "":
                    break
                else:
                    error("INVALID INPUT!! CHOOSE BETWEEN(1-3)")
            due_date = input(f"Due : [{task['due']}]") 
            if due_date:
                task["due"] = due_date

        while True:
            Done = input(f"Completion Status : [{'YES' if task['done'] else 'NO'}] YES/NO: ").strip().lower()
            if Done == "yes":
                task["done"] = True
                break
            elif Done == "no":
                task["done"] = False
                break
            elif Done == "":
                break
            else:
                error("INVALID INPUT!! ENTER 'YES' OR 'NO'")
        save_task(tasks)
        success("TASKS UPDATED")
        break 

def done_status(index):
    if 0<= index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
        save_task(tasks)
    else:
        info("TASK DOESN'T EXIST!!")
        info(f"TASK COUNT: {len(tasks)}")

while True:
    print("\n-------WELCOME--------")
    print("---------TO-----------")
    print("-----TASK MANAGER-----")
    print("\n 1.ADD TASK 2.VIEW TASK 3.DELETE TASK 4.UPDATE TASK 5.MARK COMPLETION STATUS 6.EXIT ")
    str_choice = (input("\nchoose: "))
    if not str_choice.isdigit():
        error("INVALID INPUT")
        continue
    choice = int(str_choice)
    if choice == 1:
        add_task()
    elif choice == 2:
        view_task()
    elif choice == 3:
        delete_task()
    elif choice == 4:
        update_task()
    elif choice == 5:
        while True:
            idx = input("Enter the task number: ")
            if not idx.isdigit():
                error("PLEASE ENTER A VALID NUMBER!!")
                continue
            
            idx = int(idx) - 1
            done_status(idx)
            break
    elif choice == 6:
        break
    else:
        error("INVALID INPUT!!")




        
        
        

        


        
    