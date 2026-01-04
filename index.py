import snowflake.connector

# jhonsnow = snowflake.connector.connect(
# user="sameer",
# password="Reemas@02417629",
# account="takyico-lq14894",
# warehouse="COMPUTE_WH",
# database="MYAPP",
# schema="PUBLIC",
# role="ACCOUNTADMIN"
# )

# rundb= jhonsnow.cursor()
# rundb.execute("select current_warehouse()")
# warehouse=rundb.fetchone()[0]

# print(warehouse,"connected")

# rundb.execute("select * from student")
# toView= rundb.fetchall()

# for x in toView:
#     print("first name :",x[0],"\n")
#     print("LastName:",x[1],"\n")
#     print("email :",x[2],"\n")
#     print("street :",x[3],"\n")
#     print("city:",x[4],"\n")
#     print("start date :",x[5],"\n")
#     print("=======================")