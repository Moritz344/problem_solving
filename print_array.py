def print_array(arr):
    s = ""
    for i in arr:
        s += str(i) + ","
    print(s[0:len(s)-1])

        
  
print_array(["h","a","l","l","o"])
