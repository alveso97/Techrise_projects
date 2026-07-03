rows = 5
# right angle traingle left
for i in range(1, rows + 1):  # 1, 5 +1 = 1,6
    #
    print(" " * (rows - 1 ), end="")  
    print("* " * i)
    
print("=" * 30)   

    #doted pyramide
for i in range(1, rows + 1):  # 1, 5 +1 = 1,6
    #
    print(" " * (rows - i ), end="")  
    print("* " * i)
    
print("=" * 30)
print("+" * 30)
#inverted doted pyramide
for i in range(rows,0, -1):  # start from 5 to 0 decreasing by 1
    #
    print(" " * (rows - i ), end="")  
    print("* " * i)
    
print("=" * 30)

# doubles pyramide
for i in range(1, rows +1 ):  # start from 5 to 0 decreasing by 1
    #
    print(" " * (rows - i ), end="")  
    print("* " * i)
    
for i in range(rows,0,-1):  # start from 5 to 0 decreasing by 1
    #
    print(" " * (rows - i ), end="")  
    print("* " * i)

