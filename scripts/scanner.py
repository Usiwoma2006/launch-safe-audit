import os

SKIP = {"node_modules", ".git", ".next", "dist"}

def list_files(folder):
    file_list = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for filename in filenames:
            file_list.append(os.path.join(dirpath, filename))
    return sorted(file_list)
if __name__ == "__main__":
    print(list_files("tests"))