import os
current_dir = os.getcwd()
def my_CWD():
    current_dir = os.getcwd()
    print(current_dir)
    
# my_CWD()

def check_file_cwd(name):
    """this program take one arg name and check
    if the files exist in the directory
    then return feedback"""
    files = []
    get_files_dir = os.listdir(current_dir)
    for file in get_files_dir:
        ext = os.path.splitext(file)[1]
        ext2 = ".csv"
        if ext == ".csv":
             files.append(file)
             if name in files:
                return f"{name} exist"
             elif name + ext2 in files:
                return f"{name} Exist.."
    if name not in files:
        return "file does not  exist.Creating file.. "
    
                
