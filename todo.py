import datetime


id = 0
class Task:
    global current_date
    global id
    def __init__(self, title, deadline, priority = 1, description="no_desc", date_registered=datetime.datetime.now()):
        id = id+1
        self.id = id
        self.title = title
        self.description = description
        self.date_registered = date_registered
        self.deadline = deadline
        self.phase = 0
        self.priority = priority
        print("created task with ID: ", id)


def spawn_task(title, deadline, priority = 1, description="no_desc", date_registered=datetime.datetime.now()):
    task = Task(title, deadline, priority, description, date_registered)
    task.phase = "To do"


task_dict = {}
todo_list = []
in_progress_list = []
done_list = []
if __name__ == '__main__':
    tasklist.append(Task("Task 1", datetime.datetime.now()))
    tasklist.append(Task("Task 2", datetime.datetime.now()))

    action = input("What do you want to do?"
                   "0: View Task List"
                   "1: Modify Task Phase"
                   "2: Delete Task"
                   "3: Add Task"
                   )
    while action != "quit":
        if action == "1":