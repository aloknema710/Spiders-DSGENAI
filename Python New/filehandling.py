# Reading Mode
# r = open("superman.txt",'r')
# # print(r)
# # r.write("Superman is a fictional superhero appearing in American comic books published by DC Comics.")
# # r.close()

# print(r.readlines())        # returns in form of list of strings
# print(r.readable())       # True or False

# r.close()
# print(r.readable())       # No operation


# Write Mode
# fh = open("File1.txt",'w')     # even if file doesn't exists it will create one.
# print(fh)                       # if file already exits data overwritten
# print(fh.write("python"))    # return length(int) of text added.
# print(fh.writelines(["C++\n","Java"]))      # returns none, c++ will be added to same python line while java will be added to new.

# print(fh.writable())    # return bool.
# print(fh.tell())    # return current cursor pos.
# print(fh.seek(5))    # moves current cursor to specified pos.

# Append Mode
# fh = open("File1.txt","a")
# print(fh.write("\nnewText"))   #8


#Create Mode - (x) creation of new file which is not existing
fname = input("Enter Fname:")
fh = open(fname, "x")    # if file already exists it'll raise an error filealeradyexists
if fh.readable():
    print("Read")
else:
    print("No Read")
if fh.writable():
    print("writable")
else:
    print("not writeable")