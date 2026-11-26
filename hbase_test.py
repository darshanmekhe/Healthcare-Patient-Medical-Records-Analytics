import happybase

connection = happybase.Connection(
    host="localhost",
    port=9090
)

print("Connected to HBase successfully!")

print("HBase tables:")
print(connection.tables())

connection.close()
