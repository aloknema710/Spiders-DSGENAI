# palindrome s 

def checkrecursion(s,i,j):
    if i >= j:
        return True

    if s[i] != s[j]:
        return False
        # print("not plaindrome")

    return checkrecursion(s,i+1,j-1)
    
    
s = "madam"
i = 0
j = len(s)-1
# print(i,j)
print(checkrecursion(s,i,j))

# convert given decimal to binary