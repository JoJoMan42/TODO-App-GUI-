FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    with open(filepath, 'r') as file_local:
        todo_local = file_local.readlines()
    return todo_local

def write_todos(todos_arg,filepath=FILEPATH):
    """WRITE THE TO DO ITEMS LIST IN THE TEXT FILE"""
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)

def remove_todos(todos_arg, filepath=FILEPATH):

    with open(filepath, 'r') as file:
        lines = file.readlines()

    new_lines = []
    for line in lines:
        if line.strip() != todos_arg:
            new_lines.append(line)

    with open(filepath, 'w') as file:
        file.writelines(new_lines)


if __name__ == "__main__":
    print('hello!\n')
    x = input("write: ")
    print(x , type(x))
    remove_todos(x)
    print("removed!")
    
