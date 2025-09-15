import linecache
on = (str(linecache.getline("time_storage.txt", 1)).strip('\n'))
if on == "ON":
    print("It's on!")

with open ("time_storage.txt", "w") as write:
    write.write("MEBOID \nMEBOID")

with open ("time_storage.txt", "r") as read:
    print(read.read())
    print(read.readlines())