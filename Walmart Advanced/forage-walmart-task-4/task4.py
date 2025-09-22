import pandas as pd
import sqlite3

def main():
    data = "shipment_database.db"
    path = "data/"
    csv0 = "shipping_data_0.csv"
    csv1 = "shipping_data_1.csv"
    csv2 = "shipping_data_2.csv"
    
    print("Creating SQLITE3 Database for Walmart Data!")
    conn = None
    try: #catch errors on setting up db
        conn = sqlite3.connect(data)
        cursor = conn.cursor()
        
        #develop table product with unique primary key ID and name for user
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS product (
                           id INTEGER NOT NULL PRIMARY KEY,
                           name TEXT NOT NULL UNIQUE
                       );
                       """)
        
        #create table for shipment using foreign key product and primary key shipping id
        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS shipment (
                           id INTEGER NOT NULL PRIMARY KEY,
                           product_id INTEGER NOT NULL,
                           quantity INTEGER NOT NULL,
                           origin TEXT NOT NULL,
                           destination TEXT NOT NULL,
                           FOREIGN KEY (product_id) REFERENCES product(id)
                        );
                       """)
        
        conn.commit() #send to database
    except:
        print("Failed to setup database!")
        
    #alert for successful database creating
    print("Successfully made database live!")
    
    #time to read all files and insert into db
    try:
        print(f"Reading file: {csv0}")
        file0 = pd.read_csv(f"{path}{csv0}")
        file1 = pd.read_csv(f"{path}{csv1}")
        file2 = pd.read_csv(f"{path}{csv2}")
        
        file0.rename(columns={
            "origin_warehouse": "origin",
            "destination_store": "destination",
            "product_quantity": "quantity",
        }, inplace=True)
        
        insert_data_from_file(conn, file0)
        
        #merge data 1 and data 2 as asked for and then group by column identifiers
        merged_files = pd.merge(file1, file2, on="shipment_identifier", how="inner")
        group = merged_files.groupby(
            ["shipment_identifier", "product", "origin_warehouse", "destination_store"]
        ).size().reset_index(name="quantity")
        
        group.rename(columns={
            "origin_warehouse": "origin",
            "destination_store": "destination",
        }, inplace=True)
        
        insert_data_from_file(conn, group)
        print("Data insertion done!")
        
    except Exception as e:
        print("Error: ", e)
    finally:
        conn.close()
        print("Database closed!")
    

#function to grab product id key
def get_product_id(conn, product_name):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM product WHERE name = ?", (product_name,))
        result = cursor.fetchone()
        
        if result:
            return result[0]
        else:
            cursor.execute("INSERT INTO product (name) VALUES (?)", (product_name,))
            conn.commit()
            return cursor.lastrowid
    except Exception as e:
        print(f"Failed to retrieve or insert product name to db!\nError: {e}")
        
#function to insert data from file
def insert_data_from_file(conn, file):
    try:
        cursor = conn.cursor()
        for index, row in file.iterrows():
            product_id = get_product_id(conn, row["product"])
            cursor.execute("""
                        INSERT INTO shipment (product_id, quantity, origin, destination)
                        VALUES (?, ?, ?, ?)
                        """,
                        (product_id, int(row["quantity"]), row["origin"], row["destination"])) #inserting values from shipment files into database
        conn.commit()
    except Exception as e:
        print(f"Failed to insert file data into shipment database!\nError: {e}")


    
    
    
if __name__ == "__main__":
    main()
    
    