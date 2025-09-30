import json
import sys 
import uuid


def load_tasks():
    try:
        with open("tasks.json","r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []


def save_tasks(tasks_list):
    with open("tasks.json","w") as file :
        json.dump(tasks_list,file,indent = 2)


if __name__ == "__main__":
    if len(sys.argv)<2:
        print("Error: No command provided.")
        print("Usage: python tracker.py <command> [arguments]")
        exit()
    command = sys.argv[1]

    if command == 'add' :
        #basic command line command will be python tracker.py add Committing_to_Github
        if len(sys.argv)<3 :
            print("ERROR : Task Title is Missing.")
        Title = sys.argv[2]
        #using uuid module to generate unique ids for each tasks 
        new_id = str(uuid.uuid4())
        Task = {"Task_ID":new_id,"Task_Title":Title, "Status":"Todo"}
        cur_list = load_tasks()
        cur_list.append(Task)
        save_tasks(cur_list)
        print(f"Task added : {Title}")

    elif command == 'update_status' :
        if len(sys.argv)<3 :
            print("ERROR : Task Id is Missing.") 
        ID = sys.argv[2]
        found = False
        
        cur_list = load_tasks()
        for i in range(len(cur_list)):
            
            if ID in cur_list[i].values():
                cur_list[i]["Status"]="Completed"
                save_tasks(cur_list)
                found = True
        if found == False:
            print("Task does not exist")
            

        

            
    elif command == 'delete':
        if len(sys.argv)<3 :
            print("ERROR : Task ID is Missing.")
        ID = sys.argv[2]
        cur_list = load_tasks()
        found = False
        for i in range(len(cur_list)):
            print(i)
            if ID in cur_list[i].values():
                cur_list.pop(i)
                save_tasks(cur_list)
                print("deleted successfully")
                found = True 
        if found == False:
            print("Task does not exist")
            
    elif command == 'view':
        view_list = load_tasks()
        if not view_list:
            print("List is empty")
        print(view_list)




    

