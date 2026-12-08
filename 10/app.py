with open("/home/filedir/text.txt") as src, open("/home/otherfiledir/text.txt", "w") as dst:
    data = src.read()
    dst.write(data)
print("Скопировано в /home/otherfiledir/text.txt:")
print(data, end="")
