import pyodbc

def get_connection():
    try:
        print("🔌 Attempting to connect to database...")
        connection = pyodbc.connect(
            'DRIVER={ODBC Driver 18 for SQL Server};'
            'SERVER=dist-6-505.uopnet.plymouth.ac.uk;'
            'DATABASE=CW2;'
            'UID=CShelleyCarroll;'
            'PWD=RydA157+;'
        )
        print("✅ Connection successful!")
        return connection
    except Exception as e:
        print("❌ DB Connection Error:", e)
        return None
