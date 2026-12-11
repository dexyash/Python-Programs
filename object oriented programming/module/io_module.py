import io
with io.open("example.txt","r",encoding="utf-8")as f:
    content = f.read()
    print(content)
