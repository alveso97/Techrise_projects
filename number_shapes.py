row = 5
for i in range(1, row + 1):
    #setting triangle number patt
    ## rectangle
    for x in range(row-1):
        print(x, end=" ")
    print()
    
##### triangle
for i in range(1, row + 1):
    #setting triangle number patt
    ## rectangle
    ### spacings
    for x in range(row - 1):
        print(" ", end=" ")
    for k in range(1, i + 1):
        print(k, end=" ")    
    print()
    
    
    
##### trpezium
for i in range(1, row + 1):
    #setting trapezium number patt
   
    ### spacings
    for j in range(row - 1):
        print(j, end=" ")
    # Print numbers going UP (1 to i)
    for k in range(1, i + 1):
        print(k, end=" ")  
        
    print()
        
##### pyramide
for i in range(1, row + 1):  # 1, 5 +1 = 1,6
    #print(i)
    # Print spaces
    for j in range(row - i):
        print(" ", end=" ")
    
    # Print numbers going UP (1 to i)
    for k in range(1, i + 1):
        print(k, end=" ")
    
    # Print numbers going DOWN (i-1 down to 1)
    for k in range(i - 1, 0, -1):
        print(k, end=" ")   
        
     
    print()