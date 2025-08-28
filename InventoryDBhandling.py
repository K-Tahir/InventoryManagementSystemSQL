#Bismillah
import mysql.connector as con
# Connectng with  local SQL 
DB = con.connect(
    host="127.0.0.1",
    user="root",
    password="shahla@1"
)
# Printing Message 
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("DB is Connected")
# Defining Cursor 
cursor = DB.cursor()
# Setting cursor to Database "Inventory"
cursor.execute("use Inventory")
# Generate next serial number by adding 1 on last serial number.
def srno ():
    query = "Select Max(Sr_no) from product_master"
    cursor.execute(query)
    result = cursor.fetchone()[0]
    sr = result + 1
    return sr
# Function to exit program safely.
def exxit():
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("Exiting...")
    exit
# Function to Search all data available in table.
def Searchall():
    cursor.execute("Select * From product_master")
    data = cursor.fetchall()
    for i in data:
        print(i)

def check(productName):
    try:
        query = "SELECT COUNT(*) FROM product_master WHERE Product = %s"
        cursor.execute(query, (productName,))
        result = cursor.fetchone()  # Fetch the result of the query
        
        if result[0] > 0:
            print(f"Product '{productName}' exist...")
            
            return True
        else:
            print(f"Product '{productName}' doesn't Exist...")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            return False  
    except con.connector.Error as err:
        print(f"Error: {err}")
        return None  # Return None to indicate an error occurred

def check_for_sr(sr):
    try:
        query = "SELECT COUNT(*) FROM product_master WHERE Sr_no = %s"
        cursor.execute(query, (sr,))
        result = cursor.fetchone()  # Fetch the result of the query
        
        if result[0] > 0:
            print(f"Sr_no '{sr}' exist...")
            return True
        else:
            print(f"Sr_no '{sr}' doesn't Exist...")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            return False  
    except con.connector.Error as err:
        print(f"Error: {err}")
        return None  # Return None to indicate an error occurred

def check_uniqueness(productName):
    try:
        query = "SELECT COUNT(*) FROM product_master WHERE Product = %s"
        cursor.execute(query, (productName,))
        result = cursor.fetchone()  # Fetch the result of the query
        
        if result[0] > 0:
            print(f"Product '{productName}' already exists...")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            return False  # Indicate that the product already exists
        else:
            return True  # Indicate that the product is unique
    except con.connector.Error as err:
        print(f"Error: {err}")
        return None  # Return None to indicate an error occurred

def Insert_Func():
    while True:
        sr_no = srno()  # Generate serial number (assuming `srno()` is defined)
        print(f"Sr_no is {sr_no}")
        
        p_i = input("Please enter the unique product name:- ")
        is_unique = check_uniqueness(p_i)
        
        if is_unique is None:
            print("Error occurred while checking uniqueness. Please try again.")
            continue
        elif not is_unique:
            continue  

        p_n = input("Enter Product name:- ")
        Catg = input("Enter Category of Product:- ")
        u_p = float(input("Enter Price of Product:- "))
        p_d = input("Enter Product description:- ")
        l_d = input("Enter launch Date of Product (YYYY-MM-DD):- ")
        Co = input("Enter Company/Brand Name:- ")
        m_i = input("Enter Country of Manufacture:- ")

        try:
            query = "INSERT INTO product_master Values (%s, '%s', '%s', '%s', %s, '%s', '%s', '%s', '%s')"%(sr_no, p_i, p_n, Catg, u_p, p_d, l_d, Co, m_i)
            cursor.execute(query)
            DB.commit()
            print("Data inserted successfully!")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        except con.connector.Error as err:
            print(f"Error: {err}")

        ask_more = input("Do you want to insert more data (Y/N)? ")
        if ask_more.lower() == 'n':
            print("ThankYou...")
        else:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            break
        Main()

def Search_Func():
    while True:
        Ask1 = input("Do You Want to fire search query for Whole Table (Y or N):- ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        if Ask1 == 'Y' or Ask1 == 'y':
            Searchall()
            Main()
            break
        flag = 0
        Pro = input("Enter Product of which you want to search data:- ")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        query = "Select * from product_master where Product = '%s'"%(Pro)
        cursor.execute(query)
        data = cursor.fetchall()
        for i in data :
            print("______________________________________________________________")
            print(i)
            print("______________________________________________________________")
            flag = 1
        if flag == 0:
            print(f"No Record were Found...\nWith these product---{Pro}")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Ask = input("Do You Want To Search More (Y or N)")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        if Ask == 'N' or Ask == 'n':
            Main()
            break
        else:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        
def update_Column_zero():
    sr = int(input("Enter (Sr_no) you want to update Product:- "))
    Check_pro = check_for_sr(sr)
    while Check_pro == True:
        pro = input("Enter New Product:- ")
        query = "Update product_master SET Product = '%s' where Sr_no = '%s'"%(pro, sr)
        cursor.execute(query)
        DB.commit()
        print(f"Product of {sr} were Updated to {pro}")
        break

def update_Column_one():
    pro = input("Enter (Product) you want to update Pro_Name:- ")
    Check_pro = check(pro)
    while Check_pro == True:
        pro_N = input("Enter New Product Name:- ")
        query = "Update product_master SET Pro_name = '%s' where Product = '%s'"%(pro_N,pro)
        cursor.execute(query)
        DB.commit()
        print(f"Product Name of {pro} were Updated to {pro_N}")
        break

def update_Column_two():
    try:
        pro = input("Enter (Product) you want to update Category:- ")
        Check_pro = check(pro)
        while Check_pro == True:
            if Check_pro is None:
                print(f"Error occured while Processing...")
            Categ = input("Enter New Category:- ")
            query = "Update product_master SET Category = '%s' where Product = '%s'"%(Categ,pro)
            cursor.execute(query)
            DB.commit()
            print(f"Category of {pro} were Updated to {Categ}")
            break
    except con.connector.Error as err:
            print(f"Error: {err}")

def update_Column_three():
    pro = input("Enter (Product) you want to update Unit_Price:- ")
    Check_pro = check(pro)
    while Check_pro == True:
        Price = int(input("Enter New Unit_Price:- "))
        query = "Update product_master SET Unit_price = %s where Product = '%s'"%(Price,pro)
        cursor.execute(query)
        DB.commit()
        print(f"Unit Price of {pro} were Updated to {Price}")
        break

def update_Column_four():
    pro = input("Enter (Product) you want to update Description:- ")
    Check_pro = check(pro)
    while Check_pro == True:
        Description = input("Enter New Description:- ")
        query = "Update product_master SET Pro_description = '%s' where Product = '%s'"%(Description,pro)
        cursor.execute(query)
        DB.commit()
        print(f"Product Description of {pro} were Updated to {Description}")
        break

def update_Column_five():
    pro = input("Enter (Product) you want to update Launch_Date:- ")
    Check_pro = check(pro)
    while Check_pro == True:
        Date = input("Enter New Launch Date:- ")
        query = "Update product_master SET Launch_date = '%s' where Product = '%s'"%(Date,pro)
        cursor.execute(query)
        DB.commit()
        print(f"Launch Date of {pro} were Updated to {Date}")
        break

def update_Column_six():
    pro = input("Enter (Product) you want to update Company Name:- ")
    Check_pro = check(pro)
    while Check_pro == True:
        company = input("Enter New Company Name:- ")
        query = "Update product_master SET Company = '%s' where Product = '%s'"%(company,pro)
        cursor.execute(query)
        DB.commit()
        print(f"Company of {pro} were Updated to {company}")
        break

def update_Column_seven():
    pro = input("Enter (Product) of Which you want to update Made In:- ")
    Check_pro = check(pro)
    while Check_pro == True:
        madein = input("Enter New Made in Country Name:- ")
        query = "Update product_master SET Made_In = '%s' where Product = '%s'"%(madein,pro)
        cursor.execute(query)
        DB.commit()
        print(f"Made In of {pro} were Updated to {madein}")
        break

def Update_Func():
    Ask = input("""Select in Which Column you want to perform updation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
(0.Product)\n(1.Pro_name)\n(2.Catogory)
(3.Unit_Price)\n(4.Pro_Desciption)
(5.Launch_Date)\n(6.Company)
(7.Made_In)\n(8.Exit/Close)\n:- """)
    if Ask == "1":
        update_Column_one()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "0":
        update_Column_zero()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "2":
        update_Column_two()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "3":
        update_Column_three()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "4":
        update_Column_four()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "5":
        update_Column_five()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "6":
        update_Column_six()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "7":
        update_Column_seven()
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Main()
    elif Ask == "8":
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        exxit()
    else:
        print("Select Valid Number to perform update succsessfully...!")
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Update_Func()

def Delete_Func():
    pro = input("Enter the Product of which you want to delete records:- ")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    Check_pro = check(pro)
    while Check_pro == True:
        query = "Delete from product_master where Product='%s'"%(pro)
        cursor.execute(query)
        DB.commit()
        print(f"Product {pro} deleted Successfully...")
        break
    Main()

def Main():
    try:
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
        Operation = input("""What do you want to do...
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
(1. INSERTION)
(2. SEARCH)
(3.UPDATION)
(4.DELETION)
(5.EXIT/CLOSE)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
:- """)
        if Operation == "1":
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            Insert_Func()
        elif Operation == "2":
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            Search_Func()
        elif Operation == "3":
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            Update_Func()
        elif Operation == "4":
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            Delete_Func()
        elif Operation == "5":
            exxit()
        else:
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            print("Select from the given options....")
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
            Main()
    except:
        print("Something went Wrong please read instruction carefully...!")
        Main()

Main()
cursor.close()
DB.close()
