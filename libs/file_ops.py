import zipfile


def read_todo_list(file_path):
    with open(file_path, 'r') as f:
        todo_list = f.readlines()

    return todo_list

def write_todo_list(file_path, todo_list):
    with open(file_path, 'w') as f:
        f.writelines(todo_list)

def extract_zip(file_path, destination_folder):
    with zipfile.ZipFile(file_path, 'r') as zip:
        zip.extractall(destination_folder)


if __name__ == '__main__':
    todo_list = read_todo_list('files/todo_list.txt')
    print(todo_list)