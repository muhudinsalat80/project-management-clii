import argparse
from storage import load_data, save_data


data = load_data()


def add_user(name):
    data["users"].append({
        "name": name,
        "projects": []
    })
    save_data(data)
    print("User added successfully!")


def list_users():
    for user in data["users"]:
        print(user["name"])


def add_project(user_name, title):
    for user in data["users"]:
        if user["name"] == user_name:
            user["projects"].append({
                "title": title,
                "tasks": []
            })
            save_data(data)
            print("Project added!")
            return

    print("User not found")


def add_task(project_title, task_title):
    for user in data["users"]:
        for project in user["projects"]:
            if project["title"] == project_title:
                project["tasks"].append({
                    "title": task_title,
                    "completed": False
                })
                save_data(data)
                print("Task added!")
                return

    print("Project not found")


def list_projects(user_name):
    for user in data["users"]:
        if user["name"] == user_name:
            for project in user["projects"]:
                print(project["title"])
            return

    print("User not found")


parser = argparse.ArgumentParser()

parser.add_argument("--action")
parser.add_argument("--name")
parser.add_argument("--user")
parser.add_argument("--title")
parser.add_argument("--project")

args = parser.parse_args()


if args.action == "add-user":
    add_user(args.name)

elif args.action == "list-users":
    list_users()

elif args.action == "add-project":
    add_project(args.user, args.title)

elif args.action == "add-task":
    add_task(args.project, args.title)

elif args.action == "list-projects":
    list_projects(args.user)

else:
    print("Invalid command")