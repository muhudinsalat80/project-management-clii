# Python CLI Project Management Tool

## Description

This project is a **Python Command Line Interface (CLI) application** used to manage users, projects, and tasks.
Administrators can create users, assign projects to users, and add tasks to projects.
The system stores data using **JSON file storage** and uses **argparse** for command line commands.



## Features

* Create users
* List all users
* Add projects to users
* Assign tasks to projects
* Store and retrieve data using JSON
* Simple CLI commands using argparse


## Requirements

* Python 3.10 or higher

Install dependencies using:

pip install -r requirements.txt


## Project Structure

project-management-cli/

main.py → CLI entry point
user.py → User class
project.py → Project class
task.py → Task class
storage.py → File storage handling
data.json → Local data storage
requirements.txt → Project dependencies
README.md → Project documentation



## CLI Commands

### Add a User

python main.py --action add-user --name Alex



### List Users

python main.py --action list-users



### Add a Project

python main.py --action add-project --user Alex --title "CLI Tool"



### Add a Task

python main.py --action add-task --project "CLI Tool" --title "Write code"


### List Projects for a User

python main.py --action list-projects --user Alex



## Data Storage

All data is stored locally in a **data.json** file using Python's JSON module.



## Author

Muhudin Salat
