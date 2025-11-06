import mysql.connector
from mysql.connector import Error

def create_connection():

    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''
            database='ipt2_307_domingo'
        )

        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"Successfully connected to MySQL Server version {db_info} \n")

        return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None
    
def create_table(connection):

    try:
        cursor = connection.cursor()

        create_table_query = """
        CREATE TABLE resumes (
          id INT AUTO_INCREMENT PRIMARY KEY,
          full_name VARCHAR(100) NOT NULL,
          age INT CHECK (age BETWEEN 18 AND 70),
          address VARCHAR(255) NOT NULL,
          phone VARCHAR(20),
          email VARCHAR(100),
        job_title VARCHAR(100),
        summary TEXT
      );
        )
        """
        cursor.execute(create_table_query)
        connection.commit()
        print("Table 'user' create successfully \n")
        cursor.close()
        cursor.close()
    except Error as e:
        print(f"Error creating table: {e}")

def get_user_input():

    print("=" * 40)
    print("Enter User Information")
    print("=" * 40)

    name = input("Enter name: ").strip()

    while True:
        try:
            age = int(input("Enter age:"))
            break
        except ValueError:
            print("Please enter valid number for age")

    address - input("Enter address: ").strip()

    return name, age, address

def insert_user_data(connection, name, age, address):

    try:
        cursor = connection.cursor()

        insert_query = "INSERT INTO user (name, age, address) (%s, %s, %s)"
        user_data = (name, age, address)

        cursor.execute(insert_query, user_data)
        connection.commit()
        print(f"\n Record Inserted successfull for {name} \n ")

    except Error as e:
        print(f"Error inserting data: {e} ")

def retrieve_data(connection):

    try:
        cursor = connection.cursor()

        select_query = "SELECT * FROM users"
        cursor.execute(select_query)

        record = cursor.fetchall()

        if records:
            print("\n" + "=" * 60)
            print("All Users in Database")
            print("=" * 60)
            for record in records:
                print(f"ID: {record[0]}")
                print(f" name: {record[1]}")
                print(f" Age: {record[2]}")
                print(f" Address: {[3]}")

        else:

