import argparse
import json
import datetime
import os

def add_task(**kwargs):

    # title preprocessing 
    kwargs["title"] = kwargs["title"].strip()

    if kwargs["title"] == "":
        print("Task name can not be blank")
        return None
    
    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")
        
    with open("store.json", "r") as f:
        data = json.load(f)

    id = len(data) + 1001

    id_dict = {"ID": id}
    kwargs = {**id_dict, **kwargs}
    kwargs["is_completed"] = False

    for d in data:
        if d["title"] == kwargs["title"]:
            print(f"Task already exists with ID:{d["ID"]}")
            return None

    if kwargs["due_date"]:
        kwargs["due_date"] = kwargs["due_date"].isoformat()
    
    data.append(kwargs)

    with open("store.json", "w") as f:
        json.dump(data, f, indent=4)

    print(f"Task added [ID: {id}] {kwargs['title']}")


def list_task_pending():

    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")

    with open("store.json", "r") as f:
        data = json.load(f)

    tasks = []
    for d in data:
        if d["is_completed"] == False:
            tasks.append(d)
    
    if len(tasks) == 0:
        print("No pending tasks")
        return
    else:
        print("Pending tasks: \n")    
        for task in tasks:
            print(task)

def list_task_completed():

    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")

    with open("store.json", "r") as f:
        data = json.load(f)
    
    tasks = []
    for d in data:
        if d["is_completed"] == True:
            tasks.append(d)
    
    if len(tasks) == 0:
        print("No completed tasks")
        return
    else:
        print("Completed tasks: \n")    
        for task in tasks:
            print(task)

def done_task(task_id):

    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")

    with open("store.json", "r") as f:
        data = json.load(f)

    if data == []:
        print("No task found")
    else:
        for d in data:
            if d["ID"] == int(task_id):
                if d["is_completed"] == False:
                    d["is_completed"] = True
                    print(f"Task: {task_id} is marked as completed")
                    with open("store.json", "w") as f:
                        json.dump(data, f, indent=4)
                    return
                else:
                    print(f"Task: {task_id} was already completed")
                    return
        print("No task found")

def view_task(task_id):
    
    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")

    with open("store.json", "r") as f:
        data = json.load(f)

    if data == []:
        print("No task found")
    else:
        for d in data:
            if d["ID"] == int(task_id):
                print(d)
                return
        print("No task found")

def update_task(**kwargs):
    
    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")
    
    with open("store.json", "r") as f:
        data = json.load(f)

    priority_change = False
    date_change = False

    if data == []:
        print(f"No task found with ID: {kwargs["ID"]}")
    else:
        for d in data:
            if d["ID"] == int(kwargs["ID"]):
                if kwargs["priority"] is not None:
                    d["priority"] = kwargs["priority"]
                    priority_change = True
                
                if kwargs["due_date"] is not None:
                    d["due_date"] = kwargs["due_date"].isoformat()
                    date_change = True
                break
                
        with open("store.json", "w") as f:
            json.dump(data, f, indent=4)

        if date_change is True:
            print(f"Due date of Task: {kwargs["ID"]} changed to {kwargs['due_date']}")
        if priority_change is True:
            print(f"Priority of Task: {kwargs["ID"]} changed to {kwargs['priority']}")
        if date_change is False and priority_change is False:
            print(f"No task found with ID: {kwargs["ID"]}")


def delete_task(task_id):

    # file existence verification
    if not(os.path.exists("store.json")):
        with open("store.json", "w") as f:
            f.write("[]")
    else:
        with open("store.json", "r") as f:
            content = f.read()
            if content == "":
                with open("store.json", "w") as f:
                    f.write("[]")

    with open("store.json", "r") as f:
        data = json.load(f)

    if data == []:
        print(f"No task found with ID: {task_id}")
    else:
        removed = False
        for d in data:
            if d["ID"] == task_id:
                data.remove(d)
                removed = True
                break

        if removed == True:
            new_ID = 1000
            for d in data:
                d["ID"] = new_ID + 1
                new_ID = d["ID"]
        
            with open("store.json", "w") as f:
                json.dump(data, f, indent=4)
        
        if removed == True:
            print(f"Task: {task_id} deleted")
        else:
            print(f"No task found with ID: {task_id}")
        
    


# Top parser (Main)
parser = argparse.ArgumentParser(description="Command Line Task Manager")
sub_parser = parser.add_subparsers(dest="command", required=True)

# add parser for adding tasks functionality
add_parser = sub_parser.add_parser("add", help="use to add tasks")

add_parser.add_argument("title", help="Enter task name")
add_parser.add_argument("--priority", "-p", help="Enter priority (1 being the highest)", default=3, type=int, choices=[1,2,3])
add_parser.add_argument("--due_date", "-d",help="Enter due date in format YYYY-MM-DD", type=datetime.date.fromisoformat)

# list parser for displaying pending and completed tasks
list_parser = sub_parser.add_parser("list", help="use to see all pending and completed tasks")

list_subparser = list_parser.add_subparsers(dest="list_filter")
completed_parser = list_subparser.add_parser("completed", help="To see completed list")

# done parser for marking tasks as completed
done_parser = sub_parser.add_parser("done", help="use to mark tasks completed")
done_parser.add_argument("task_id", help="Enter task id", type=int)

# view parser to view a task of specific id
view_parser = sub_parser.add_parser("view", help="use to view a specific task")
view_parser.add_argument("task_id", help="Enter task id")

# update parser for updating only due date and priority
update_parser = sub_parser.add_parser("update", help="use to update priority or due date of a task")
update_parser.add_argument("ID", help="Enter task id", type=int)
update_parser.add_argument("--priority", "-p", help="Enter priority (1 being the highest)",type=int, choices=[1,2,3])
update_parser.add_argument("--due_date", "-d",help="Enter due date in format YYYY-MM-DD", type=datetime.date.fromisoformat)

# delete_parser for deleting pending or completed tasks
delete_parser = sub_parser.add_parser("delete", help="use to delete pending or completed tasks")
delete_parser.add_argument("ID", help="Enter task ID", type=int)

args = parser.parse_args()

if args.command == "add":
    add_task(title = args.title, priority = args.priority, due_date = args.due_date)

elif args.command == "list":
    if args.list_filter != None:
        list_task_completed()
    else:
        list_task_pending()

elif args.command == "done":
    done_task(args.task_id)

elif args.command == "view":
    view_task(args.task_id)

elif args.command == "update":
    if args.priority is None and args.due_date is None:
        print("No updates performed")
    else:
        update_task(ID = args.ID, priority = args.priority, due_date = args.due_date)

elif args.command == "delete":
    answer = input(f"Do you really want to delete task with ID: {args.ID} (yes or no): ")
    if answer.lower() == "yes":
        delete_task(args.ID)
    elif answer.lower() == "no":
        print("Delete operation haulted")
    else:
        print("Wrong input")

