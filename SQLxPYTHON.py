import mysql.connector

conn = mysql.connector.connect(host = "localhost",port = "3306",user = "root",password = "123123",database = "products",auth_plugin='mysql_native_password')
cursor = conn.cursor()
selectquery = "select * from fruits"
cursor.execute(selectquery)

records = cursor.fetchall()

print("No of fruits :",cursor.rowcount)
print("Press 1 for entire fruit data ")
print("Press 2 for particular fruit data")

detail = int(input())
if detail <= 1:
    for row in records:
        print("No.",row[0])
        print("Name:",row[1])
        print("Price:",row[2])
        print("Deliverd date:",row[3])
else:
    data = input("Enter the name of the fruit:")
    for row in records:
        if row[1] == data:
            print("No.", row[0])
            print("Name:", row[1])
            print("Price:", row[2])
            print("Deliverd date:", row[3])
            break
        else:
            print("The give fruit is not in the database")

print(" ")

#For Update data:-
change = int(input("Press '1' to update data: "))
if change == 1:
    update_name = (input("Enter the Name of the fruit you want to update: "))
    new_name = input("Enter the new name: ")

    update_query = "UPDATE fruits SET name = %s WHERE name = %s"
    cursor.execute(update_query,(new_name,update_name))
    print("The name changed successfully!")
    print(" ")

    other_data = int(input("Press 1 if you want to change other data aswell :"))
    if other_data == 1:
        old_price = float(input("Enter the price you want to change: "))
        new_price = float(input("Enter new price : "))


        updatePrice = "UPDATE fruits SET price = %s WHERE price = %s"
        cursor.execute(updatePrice,(new_price,old_price))

    conn.commit()
    print("Data updated successfully!")
else:
    print("No data updated.")
