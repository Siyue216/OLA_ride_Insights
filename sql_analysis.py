import sqlite3
import pandas as pd

# 1. Connect to a new local database file (it will create it automatically!)
conn = sqlite3.connect("ola_rides.db")

# 2. Load our clean CSV file
print("Loading clean CSV into pandas...")
df = pd.read_csv("ola_cleaned_data.csv")

# 3. Push the data into a SQL table named 'ola_rides'
print("Creating SQL table 'ola_rides'...")
df.to_sql("ola_rides", conn, if_exists="replace", index=False)
print("Database ready!")

# 4. Let's write our first actual SQL query: Checking Successful Bookings
query_1 = '''
SELECT COUNT(*) as Successful_Rides
FROM ola_rides 
WHERE Booking_Status = 'Success';
'''

# Run the query and print the result
result_1 = pd.read_sql_query(query_1, conn)
print("\n--- Successful Bookings ---")
print(result_1)

# 5. Average ride distance per vehicle type
query_2 = '''
SELECT Vehicle_Type, AVG(Ride_Distance) as Avg_Distance
FROM ola_rides
GROUP BY Vehicle_Type
ORDER BY Avg_Distance DESC;
'''
print("\n--- Average Distance per Vehicle Type ---")
print(pd.read_sql_query(query_2, conn))


# 6. Total rides cancelled by customers
query_3 = '''
SELECT COUNT(*) as Cancelled_By_Customer
FROM ola_rides
WHERE Canceled_Rides_by_Customer != 'Unknown';
'''
print("\n--- Rides Cancelled by Customers ---")
print(pd.read_sql_query(query_3, conn))


# 7. Top 5 customers who took the most rides
query_4 = '''
SELECT Customer_ID, COUNT(*) as Total_Rides
FROM ola_rides
GROUP BY Customer_ID
ORDER BY Total_Rides DESC
LIMIT 5;
'''
print("\n--- Top 5 Loyal Customers ---")
print(pd.read_sql_query(query_4, conn))

# 8. Number of rides cancelled by drivers
query_5 = '''
SELECT COUNT(*) as Cancelled_By_Driver
FROM ola_rides
WHERE Canceled_Rides_by_Driver != 'Unknown';
'''
print("\n--- Rides Cancelled by Drivers ---")
print(pd.read_sql_query(query_5, conn))

# 9. Max and Min Driver Rating for Prime Sedan
query_6 = '''
SELECT MAX(Driver_Ratings) as Max_Rating, MIN(Driver_Ratings) as Min_Rating
FROM ola_rides
WHERE Vehicle_Type = 'Prime Sedan' AND Driver_Ratings > 0;
'''
print("\n--- Prime Sedan Driver Ratings ---")
print(pd.read_sql_query(query_6, conn))

# 10. Rides paid using UPI
query_7 = '''
SELECT COUNT(*) as UPI_Rides
FROM ola_rides
WHERE Payment_Method = 'UPI';
'''
print("\n--- Rides Paid via UPI ---")
print(pd.read_sql_query(query_7, conn))

# 11. Average customer rating per vehicle type
query_8 = '''
SELECT Vehicle_Type, AVG(Customer_Rating) as Avg_Customer_Rating
FROM ola_rides
WHERE Customer_Rating > 0
GROUP BY Vehicle_Type
ORDER BY Avg_Customer_Rating DESC;
'''
print("\n--- Avg Customer Rating by Vehicle ---")
print(pd.read_sql_query(query_8, conn))

# 12. Total Booking Value for Successful Rides
query_9 = '''
SELECT SUM(Booking_Value) as Total_Revenue
FROM ola_rides
WHERE Booking_Status = 'Success';
'''
print("\n--- Total Revenue (Successful Rides) ---")
print(pd.read_sql_query(query_9, conn))

# 13. List all incomplete rides along with the reason
query_10 = '''
SELECT Booking_ID, Incomplete_Rides_Reason
FROM ola_rides
WHERE Incomplete_Rides != 'Unknown'
LIMIT 5;  -- (Limiting to 5 so we don't spam the terminal)
'''
print("\n--- Incomplete Rides (Sample) ---")
print(pd.read_sql_query(query_10, conn))

# Always close the connection when done!
conn.close()
