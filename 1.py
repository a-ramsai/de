# Q1: 
# A) Implement Basic Data Handling Commands:
# 1. Read data from CSV file
# 2. Find dimension of data
# 3. Display top 5 rows and full data

import pandas as pd

# Read data from CSV file
df = pd.read_csv("data.csv")

# Find dimension of data
print(df.shape)

# Display top 5 rows
print(df.head())

# Display full data
print(df)


# ------------------------------------------------------

# Q1:
# B) Create a partition (shopping3) for table shopping1 
# and create 3 buckets inside each partition, check partition

# Create partitioned table
"""
CREATE TABLE shopping3(
    id INT,
    product STRING,
    price INT
)
PARTITIONED BY (category STRING);
"""

# Insert into partitions
"""
INSERT INTO shopping3 PARTITION(category='electronics')
VALUES (1, 'mobile', 10000);

INSERT INTO shopping3 PARTITION(category='clothes')
VALUES (2, 'shirt', 500);
"""

# Create bucketed table (3 buckets)
"""
CREATE TABLE shopping_bucket(
    id INT,
    product STRING,
    price INT
)
CLUSTERED BY (id) INTO 3 BUCKETS;
"""

# Enable bucketing
"""
SET hive.enforce.bucketing = true;
"""

# Check partitions
"""
SHOW PARTITIONS shopping3;
"""