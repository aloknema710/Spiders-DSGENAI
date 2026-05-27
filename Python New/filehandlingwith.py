# with block in file handling is used to open the file and close it automatically
# with open("superman.txt") as fh:     # default mode is read in open statement
#     print(fh.read())
#     # fh.close()
#     if fh.closed:
#         print("fclose")
#     else:
#         print("fnotclose")
# if fh.closed:
#         print("fclose")
# else:
#     print("fnotclose")

# special Modes - 1. r+(read an write) 2.w+(write an read) 3.a+(append an read) 4.x+(exclusive create and read/write)
#      |
#    overcomes the limitations from previous methods

sfh = open("newfile.txt",'r+')
print(sfh.read())
sfh.write("\nFile")
print(sfh.read())