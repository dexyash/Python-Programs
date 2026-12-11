import os
cwd = os.getcwd()
print("Current working directory:",cwd)
with open("sample.txt","w") as f:
    f.write("Text file")
print(os.path.exists("sample.txt"))
os.remove("sample.txt")