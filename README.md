# Healthcare Patient Medical Records Analytics

## Project Overview
This project focuses on analyzing healthcare patient visit records using Big Data technologies. It processes hospital visit data to generate department-wise statistics and patient-level billing insights.

The project uses Hadoop, MapReduce, PySpark, and HBase to store, process, analyze, and retrieve healthcare records.

## Technologies Used
- **Python** – Data processing and HBase data loading
- **Hadoop HDFS** – Distributed data storage
- **Hadoop MapReduce** – Department-wise visit analysis
- **PySpark** – Patient-level data analytics
- **HBase** – NoSQL database for patient records
- **HappyBase** – Python library for HBase connectivity

## Dataset Description
The dataset contains healthcare visit information with the following fields:

| Column | Description |
|---|---|
| Visit_ID | Unique visit identification |
| Patient_ID | Patient identification |
| Doctor | Doctor name |
| Department | Hospital department |
| Diagnosis | Patient diagnosis |
| Medicine | Prescribed medicine |
| Amount | Medical billing amount |
| Visit_Date | Date of hospital visit |

## Project Modules

### 1. HDFS Data Storage
- Stores healthcare visit data in Hadoop Distributed File System.
- Provides distributed storage for the dataset.

### 2. MapReduce Analysis
- Calculates department-wise patient visit counts.
- Analyzes visits across Cardiology, Neurology, and Orthopedics.

### 3. PySpark Analytics
- Performs patient-level analytics.
- Calculates total visits and billing amounts for each patient.

### 4. HBase Database
- Stores patient visit records in HBase.
- Supports patient history retrieval using HBase queries.

### 5. Python HappyBase Loader
- Connects Python with HBase.
- Loads healthcare records into HBase tables.

## Expected Analytics
- Department-wise visit counts:
  - Cardiology: 5
  - Neurology: 3
  - Orthopedics: 2

- Patient-level analysis includes:
  - Total number of visits per patient.
  - Total billing amount per patient.

## Project Structure
```text
healthcare-hbase-project/
│
├── data/
│   └── healthcare_visits.csv
│
├── mapreduce/
│
├── pyspark/
│
├── loader/
│
└── README.md
```

*Note: Update the folder structure if your actual files are arranged differently.*

## How to Run
1. Start Hadoop and HDFS services.
2. Upload the healthcare dataset to HDFS.
3. Execute the MapReduce program.
4. Run the PySpark analytics script.
5. Start HBase and its Thrift service.
6. Execute the Python HappyBase loader.
7. Use HBase shell commands to retrieve patient records.

## Learning Outcomes
- Understanding distributed data storage using HDFS.
- Implementing MapReduce for data processing.
- Performing analytics using PySpark.
- Working with HBase NoSQL databases.
- Integrating Python with HBase using HappyBase.

## Author
**Darshan Mekhe**

GitHub: https://github.com/darshanmekhe
