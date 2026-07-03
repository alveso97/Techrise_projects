import csv
import os

name = "f.csv"
search_name = 'dan' 
age = str(60)
with open(name, 'r') as file:
    reader = csv.reader(file)
    header = next(reader)
    for x in reader:
       #S print(x)
        for y in x:
            print(y)
            
           
csv_name="main"
name, extension = os.path.splitext(csv_name) 


name,extension = os.path.splitext(csv_name)
if extension != ".csv":
    csv_name += ".csv"
print(name)
print(extension)  
print(csv_name)
            
    
    