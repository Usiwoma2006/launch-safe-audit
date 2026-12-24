import os

SKIP = {"node_modules", ".git", ".next", "dist"}

def list_files(folder):
    file_list = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for filename in filenames:
            file_list.append(os.path.join(dirpath, filename))
    return sorted(file_list)
def read_lines(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.readlines()
if __name__ == "__main__":
    for path in list_files("tests"):
        for number, line in enumerate(read_lines(path), start=1):
            print(path, number, line.rstrip())