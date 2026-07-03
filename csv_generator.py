import csv
from current_dir import check_file_cwd as fcheck
import os
current_dir = os.getcwd()
csv_name = input("enter csv file name: ")

name,extension = os.path.splitext(csv_name)
if extension != ".csv":
        csv_name += ".csv"
        result_check =fcheck(csv_name) 
        print(result_check)


     
     
if os.path.exists(csv_name):
    print("File exist. Appending files...")
    header = ['Name', 'Age', 'gender']
    row_1 = []
    row_2 = []
    row_3 = []
    for row in header:
             if row == "Name":
                 resp_1 = str(input("enter row 1 name: "))
                 resp_2 = str(input("enter row 2 name: "))
                 resp_3 = str(input("enter row 3 name: "))
                 
                 row_1.append(resp_1)
                 row_2.append(resp_2)
                 row_3.append(resp_3)
             if row == "Age":
                 resp_1 = str(input("enter row 1 age: "))
                 resp_2 = str(input("enter row 2 age: "))
                 resp_3 = str(input("enter row 3 age: "))
                 row_1.append(resp_1)
                 row_2.append(resp_2)
                 row_3.append(resp_3)
             if row == "gender":
                 resp_1 = str(input("enter row 1 gender: "))
                 resp_2 = str(input("enter row 2 gender: "))
                 resp_3 = str(input("enter row 3 gender: "))
                 row_1.append(resp_1)
                 row_2.append(resp_2)
                 row_3.append(resp_3)
        
    with open(csv_name, 'a', newline='') as files:
        writer = csv.writer(files)
        writer.writerow(row_1) # entering rows into the headers
        writer.writerow(row_2)
        writer.writerow(row_3)

    print("=" * 30)
    print(row_1)
    print(row_2)
    print(row_3)
    print("=" * 30)
    print(f"The above rows succefully added to {csv_name}")

    
    ## ////////////// creating new files starts when either name nor name.csv exist
else: 
    # name,extension = os.path.splitext(csv_name)
    # if extension != ".csv":
    #     csv_name += ".csv"


    with open(csv_name, 'w', newline='') as file:
         writer = csv.writer(file)
         writer.writerow(['Name', 'Age', 'gender'])  # Header row
         print(f"Created {csv_name} with headers!")

         header = ['Name', 'Age', 'gender']
         row_1 = []
         row_2 = []
         row_3 = []
         for row in header:
             if row == "Name":
                 resp_1 = str(input("enter row 1 name: "))
                 resp_2 = str(input("enter row 2 name: "))
                 resp_3 = str(input("enter row 3 name: "))
                 row_1.append(resp_1)
                 row_2.append(resp_2)
                 row_3.append(resp_3)
             if row == "Age":
                 resp_1 = str(input("enter row 1 age: "))
                 resp_2 = str(input("enter row 2 age: "))
                 resp_3 = str(input("enter row 3 age: "))
                 row_1.append(resp_1)
                 row_2.append(resp_2)
                 row_3.append(resp_3)
             if row == "gender":
                 resp_1 = str(input("enter row 1 gender: "))
                 resp_2 = str(input("enter row 2 gender: "))
                 resp_3 = str(input("enter row 3 gender: "))
                 row_1.append(resp_1)
                 row_2.append(resp_2)
                 row_3.append(resp_3)
        
    with open(csv_name, 'a', newline='') as files:
        writer = csv.writer(files)
        writer.writerow(row_1) # entering rows into the headers
        writer.writerow(row_2)
        writer.writerow(row_3)

    print("=" * 30)
    print(row_1)
    print(row_2)
    print(row_3)
    print("=" * 30)
    print(f"The above rows succefully added to {csv_name}")