#--- Libraries
import os
import shutil
import fnmatch

#--- Functions
def command_process(user_input):
    input_split = user_input.split(" ")

    if len(input_split) == 1:
        command = input_split[0]
        argument_1 = ""
        argument_2 = ""
    elif len(input_split) == 2:
        command = input_split[0]
        argument_1 = input_split[1]
        argument_2 = ""
    else:
        command = input_split[0]
        argument_1 = input_split[1]
        argument_2 = input_split[2]

    if command == "pwd":
        print(os.getcwd())
    elif "cd" in user_input:
        if argument_1 == "":
            print("Invalid Command")
            return
        try:
            os.chdir(argument_1)
            print(argument_1)
        except FileNotFoundError:
            print("404")
    elif command == "ls":
        directories = [
            name for name in os.listdir(".")
            if os.path.isdir(name)
        ]

        files = [
            name for name in os.listdir(".")
            if os.path.isfile(name)
        ]

        if argument_1 == "":
            for directory in directories:
                print(directory)
            for file in files:
                print(file)
        elif argument_1 == "-l":
            for directory in directories:
                print(directory)
            for file in files:
                print(f"{file} {os.stat(file).st_size}")
        elif argument_1 == "-lh":
            for directory in directories:
                print(directory)
            for file in files:
                if os.stat(file).st_size < 1024:
                    print(f"{file} {int(os.stat(file).st_size)}B")
                elif 1024 <= os.stat(file).st_size < 1024 ** 2:
                    print(f"{file} {int(os.stat(file).st_size / 1024)}KB")
                elif 1024 ** 2 <= os.stat(file).st_size < 1024 ** 3:
                    print(f"{file} {int(os.stat(file).st_size / (1024 ** 2))}MB")
                elif os.stat(file).st_size > 1024 ** 3:
                    print(f"{file} {int(os.stat(file).st_size) / (1024 ** 3)}GB")
    elif command == "rm":
        if argument_1 == "":
            print("Specify the file or directory")
        elif fnmatch.fnmatch(argument_1, ".*"):
            files = [
                name for name in os.listdir(".")
                if os.path.isfile(name)
            ]
            matches = fnmatch.filter(files, f"*{argument_1}")
            if matches:
                for match in matches:
                    os.remove(match)
            else:
                print(f"File extension {argument_1} not found in this directory")
        elif not os.path.exists(argument_1):
            print("No such file or directory")
        elif os.path.isdir(argument_1):
            for root, dirs, files in os.walk(argument_1, topdown=False):
                for file in files:
                    os.remove(os.path.join(root, file))
                for dir_name in dirs:
                    os.rmdir(os.path.join(root, dir_name))
        elif os.path.isfile(argument_1):
            os.remove(argument_1)
    elif command == "mv":
        cwd = os.getcwd()
        if argument_1 == "" or argument_2 == "":
            print("Specify the current name of the file or directory and the new location and/or name")
        elif fnmatch.fnmatch(argument_1, ".*"):
            files = [
                name for name in os.listdir(".")
                if os.path.isfile(name)
            ]
            matches = fnmatch.filter(files, f"*{argument_1}")
            if matches:
                for match in matches:
                    if os.path.exists(f"{argument_2}/{match}"):
                        continue_input = input(f"{match} already exists in this directory. Replace? (y/n)")
                        if continue_input == "y":
                            os.remove(f"{argument_2}/{match}")
                            shutil.move(match, argument_2)
                        else:
                            continue
                    else:
                        shutil.move(match, argument_2)
            else:
                print(f"File extension {argument_1} not found in this directory")
        elif not os.path.exists(argument_1):
            print("No such file or directory")
        elif os.path.exists(f"{argument_2}/{argument_1}"):
            print("The file or directory already exists")
        elif os.path.isfile(argument_2):
            print("The file or directory already exists")
        elif len(input_split) > 3:
            print("Specify the current name of the file or directory and the new location and/or name")
        else:
            shutil.move(argument_1, argument_2)
    elif command == "mkdir":
        if argument_1 == "":
            print("Specify the name of the directory to be made")
        elif os.path.exists(argument_1) or os.path.exists(argument_2):
            print("The directory already exists")
        else:
            os.mkdir(argument_1)
    elif command == "cp":
        if argument_1 == "" or argument_2 == "":
            print("Specify the file")
        elif len(input_split) > 3:
            print("Specify the current name of the file or directory and the new location and/or name")
        elif fnmatch.fnmatch(argument_1, ".*"):
            files = [
                name for name in os.listdir(".")
                if os.path.isfile(name)
            ]
            matches = fnmatch.filter(files, f"*{argument_1}")
            if matches:
                for match in matches:
                    if os.path.exists(f"{argument_2}/{match}"):
                        continue_input = input(f"{match} already exists in this directory. Replace? (y/n)")
                        if continue_input == "y":
                            shutil.copy2(match, argument_2)
                        else:
                            continue
                    else:
                        shutil.copy2(match, argument_2)
            else:
                print(f"File extension {argument_1} not found in this directory")
        elif not os.path.exists(argument_1):
            print("No such file or directory")
        elif os.path.exists(f"{argument_2}/{argument_1}"):
            print(f"{argument_1} already exists in this directory")
        else:
            shutil.copy2(argument_1, argument_2)
    elif "quit" in user_input:
        return False
    else:
        print("Invalid Command")

    return True

#--- Main
os.chdir('module/root_folder')

print("Input the command")

while True:
    user_input = input()
    if not command_process(user_input):
        break
