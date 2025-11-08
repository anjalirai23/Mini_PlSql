import mysql.connector
from mysql.connector import Error

def create_db():
    con = None  #  Initialize first
    try:
        # Connect to MySQL server (update credentials)
        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="2323",
            database="ims"  # Must exist
        )

        if con.is_connected():
            cur = con.cursor()

            # Employee table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS employee (
                    eid INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100),
                    email VARCHAR(100),
                    gender VARCHAR(10),
                    contact VARCHAR(20),
                    dob VARCHAR(20),
                    doj VARCHAR(20),
                    pass VARCHAR(100),
                    utype VARCHAR(20),
                    address TEXT,
                    salary VARCHAR(20)
                )
            """)

            # Supplier table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS supplier (
                    invoice INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100),
                    contact VARCHAR(20),
                    description TEXT
                )
            """)

            # Category table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS category (
                    cid INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100)
                )
            """)

            # Product table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS product (
                    pid INT AUTO_INCREMENT PRIMARY KEY,
                    category VARCHAR(100),
                    supplier VARCHAR(100),
                    name VARCHAR(100),
                    price VARCHAR(20),
                    qty VARCHAR(20),
                    status VARCHAR(20)
                )
            """)

            con.commit()
            print(" Tables created successfully in MySQL database!")

    except Error as e:
        print(f"Error: {e}")

    finally:
        if con is not None and con.is_connected():
            cur.close()
            con.close()
            print(" MySQL connection closed.")

# Call the function
create_db()
