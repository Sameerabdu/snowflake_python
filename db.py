import snowflake.connector
def db_connect():
    try:
        db=snowflake.connector.connect(
            user="sameer",
            password="Reemas@02417629",
            account="takyico-lq14894",
            warehouse="COMPUTE_WH",
            database="MYAPP",
            schema="PUBLIC",
            role="ACCOUNTADMIN"
        )
        db.cursor().execute("select 1")
        print("connected db ")
        return db
    except Exception as err:
        print(err,"db error")
        raise