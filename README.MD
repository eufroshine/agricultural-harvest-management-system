# Agricultural Harvest Management System

A Python application for managing agricultural harvest data with MySQL/MariaDB database in a systematic and efficient way.

**Repository Name:** `agricultural-harvest-management-system`

---

## 📋 Table of Contents

- [Key Features](#-key-features)
- [Technologies Used](#-technologies-used)
- [System Requirements](#-system-requirements)
- [Installation](#-installation)
- [Usage Guide](#-usage-guide)
- [Database Structure](#-database-structure)
- [Menu Guide](#-menu-guide)
- [Troubleshooting](#-troubleshooting)

---

## ✨ Key Features

1. **Farmer Data Management** - Add and view farmer data with location and contact information
2. **Crop Type Registry** - Manage different types of crops being grown
3. **Harvest Recording** - Record each harvest with complete details
4. **Income Report** - Automatically generate income reports from harvest data
5. **Secure Database Connection** - Using try-except for error handling
6. **User-Friendly Interface** - Interactive menu system that's easy to use

---

## 🛠 Technologies Used

| Technology | Function |
|-----------|----------|
| **Python 3.x** | Main programming language |
| **MySQL/MariaDB** | Database for storing data |
| **mysql-connector-python** | Library to connect Python with MySQL |

---

## 📦 System Requirements

- Python 3.7 or higher
- MySQL Server or MariaDB
- pip (Python Package Manager)
- Internet connection for library installation

---

## 🚀 Installation

### 1. Install Python Library

```bash
pip install mysql-connector-python
```

### 2. Create Database in MySQL

```sql
CREATE DATABASE agriculture;
```

### 3. Configure Database Connection

Edit the Python file and adjust the database configuration:

```python
system = AgriculturalSystem(
    host="localhost",
    user="root",
    password="your_mysql_password",  # Replace with your MySQL password
    database="agriculture"
)
```

### 4. Run the Program

```bash
python agricultural_system.py
```

---

## 📖 Usage Guide

### Main Menu

When you run the program, you'll see an interactive menu:

```
=== AGRICULTURAL HARVEST MANAGEMENT SYSTEM ===
1. Add Farmer
2. Add Crop Type
3. Add Harvest Record
4. View Farmer Data
5. View Harvest Records
6. Income Report
7. Exit
Select menu (1-7):
```

### Step-by-Step Instructions

**Step 1: Add Farmer Data**
- Select menu 1
- Enter farmer name, location, and contact information
- Data is automatically saved to the database

**Step 2: Add Crop Type**
- Select menu 2
- Enter crop name (rice, corn, chili, etc.)
- Data is saved to the database

**Step 3: Record Harvest**
- Select menu 3
- Select farmer ID and crop type ID
- Enter harvest date, quantity, unit, and price
- System automatically calculates total income

**Step 4: View Reports**
- Select menu 4 or 5 to view data
- Select menu 6 to view complete income report

---

## 🗄 Database Structure

### Table 1: `farmers`

Stores farmer data

| Field | Type | Description |
|-------|------|-------------|
| id | INT(11) | Farmer ID (Primary Key) |
| name | VARCHAR(100) | Farmer name |
| location | VARCHAR(100) | Agricultural location |
| contact | VARCHAR(15) | Contact number |
| created_at | TIMESTAMP | Data creation time |

### Table 2: `crop_types`

Stores crop type information

| Field | Type | Description |
|-------|------|-------------|
| id | INT(11) | Crop ID (Primary Key) |
| name | VARCHAR(50) | Crop name |
| created_at | TIMESTAMP | Data creation time |

### Table 3: `harvest_records`

Stores harvest data

| Field | Type | Description |
|-------|------|-------------|
| id | INT(11) | Harvest ID (Primary Key) |
| farmer_id | INT(11) | Farmer ID (Foreign Key) |
| crop_id | INT(11) | Crop ID (Foreign Key) |
| harvest_date | DATE | Harvest date |
| quantity | DECIMAL(10,2) | Harvest quantity |
| unit | VARCHAR(20) | Unit (kg, ton, quintal) |
| price_per_unit | DECIMAL(10,2) | Price per unit |
| notes | TEXT | Additional notes |
| created_at | TIMESTAMP | Data creation time |

---

### 1. Main Menu Interface

```
=== AGRICULTURAL HARVEST MANAGEMENT SYSTEM ===
1. Add Farmer
2. Add Crop Type
3. Add Harvest Record
4. View Farmer Data
5. View Harvest Records
6. Income Report
7. Exit
Select menu (1-7):
```

### 2. Harvest Records Table Structure (`hasil_panen`)

Harvest records table with all required fields:

```
+--------------------+----------------+------+-----+-----+---+-------+
| Field              | Type           | Null | Key | Default     | Extra |
+--------------------+----------------+------+-----+-----+---+-------+
| id                 | int(11)        | NO   | PRI | NULL        | auto_increment |
| petani_id          | int(11)        | NO   | MUL | NULL        | |
| tanaman_id         | int(11)        | NO   | MUL | NULL        | |
| tanggal_panen      | date           | NO   |     | NULL        | |
| jumlah_panen       | decimal(10,2)  | NO   |     | NULL        | |
| satuan             | varchar(20)    | YES  |     | kg          | |
| harga_per_satuan   | decimal(10,2)  | YES  |     | NULL        | |
| keterangan         | text           | YES  |     | NULL        | |
| created_at         | timestamp      | NO   |     | CURRENT_... | |
+--------------------+----------------+------+-----+-----+---+-------+
```

### 3. Crop Types Table Structure (`jenis_tanaman`)

Table storing the list of crop types:

```
+----------+-------------+------+-----+-----+---+-------+
| Field    | Type        | Null | Key | Default     | Extra |
+----------+-------------+------+-----+-----+---+-------+
| id       | int(11)     | NO   | PRI | NULL        | auto_increment |
| nama     | varchar(50) | NO   | UNI | NULL        | |
| created_at | timestamp | NO   |     | CURRENT_... | |
+----------+-------------+------+-----+-----+---+-------+
```

### 4. Farmers Table Structure (`petani`)

Table storing farmer data:

```
+----------+---------------+------+-----+-----+---+-------+
| Field    | Type          | Null | Key | Default     | Extra |
+----------+---------------+------+-----+-----+---+-------+
| id       | int(11)       | NO   | PRI | NULL        | auto_increment |
| nama     | varchar(100)  | NO   |     | NULL        | |
| lokasi   | varchar(100)  | YES  |     | NULL        | |
| kontak   | varchar(15)   | YES  |     | NULL        | |
| created_at | timestamp   | NO   |     | CURRENT_... | |
+----------+---------------+------+-----+-----+---+-------+
```

---

## 🎮 Menu Guide

### Menu 1: Add Farmer

```
Input:
Farmer Name: Budi Santoso
Location: Bekasi, West Java
Contact: 081234567890

Output:
✓ Farmer 'Budi Santoso' successfully added!
```

### Menu 2: Add Crop Type

```
Input:
Crop Name: Rice

Output:
✓ Crop 'Rice' successfully added!
```

### Menu 3: Add Harvest Record

```
Input:
Farmer ID: 1
Crop ID: 1
Harvest Date (YYYY-MM-DD): 2025-01-05
Harvest Quantity: 500
Unit (kg/ton/quintal): kg
Price per Unit: 5000
Notes: Good harvest, abundant yield

Output:
✓ Harvest record successfully added!
Total Income: Rp 2,500,000
```

### Menu 4 & 5: View Data

Displays all farmer data and harvest records in a neat table format.

### Menu 6: Income Report

```
========================================================================
INCOME REPORT
========================================================================
Farmer: Budi Santoso | Crop: Rice
  Total Harvest: 500.00 kg | Income: Rp 2,500,000
Farmer: Ahmad Wijaya | Crop: Corn
  Total Harvest: 800.00 kg | Income: Rp 4,800,000
------------------------------------------------------------------------
TOTAL INCOME: Rp 7,300,000
========================================================================
```

---

## 🔒 Security Features

The program uses **try-except** for error handling:

```python
try:
    self.conn = mysql.connector.connect(...)
    print("✓ Connection successful!")
except Error as e:
    print(f"✗ Connection error: {e}")
```

Benefits:
- Program doesn't crash on error
- Informative error messages
- Better user experience

---

## 📝 Usage Example

### Scenario: Farmer Harvests Rice

1. **Add Farmer**
   - Name: Budi Santoso
   - Location: Bekasi
   - Contact: 081234567890

2. **Add Crop Type**
   - Name: Rice

3. **Record Harvest**
   - Farmer ID: 1
   - Crop ID: 1
   - Date: 2025-01-05
   - Quantity: 500 kg
   - Price: Rp 5,000/kg
   - Total: Rp 2,500,000

4. **View Report**
   - Total income automatically displayed

---

## 🐛 Troubleshooting

### Error: "Access denied for user 'root'"
**Solution:** Make sure your MySQL username and password are correct in the configuration.

### Error: "Unknown database 'agriculture'"
**Solution:** Create the database first with the command: `CREATE DATABASE agriculture;`

### Error: "MySQL server has gone away"
**Solution:** Make sure MySQL Server is running or restart the MySQL service.

### Error: "No module named 'mysql'"
**Solution:** Install the library with: `pip install mysql-connector-python`

### Error: Connection timeout
**Solution:** Check if MySQL is running on the specified host and port.

---

## 📊 Database Diagram

```
┌─────────────────┐
│    farmers      │
├─────────────────┤
│ id (PK)         │
│ name            │
│ location        │
│ contact         │
│ created_at      │
└────────┬────────┘
         │
         │ (1:N)
         │
         ├──────────────────┐
         │                  │
         ▼                  ▼
┌──────────────────┐  ┌──────────────────┐
│  harvest_records │  │   crop_types     │
├──────────────────┤  ├──────────────────┤
│ id (PK)          │  │ id (PK)          │
│ farmer_id (FK)   │  │ name             │
│ crop_id (FK) ───┼──┤                  │
│ harvest_date     │  │ created_at       │
│ quantity         │  └──────────────────┘
│ unit             │
│ price_per_unit   │
│ notes            │
│ created_at       │
└──────────────────┘
```

---

## 🚀 Future Enhancements

Potential features for future versions:
- User authentication system
- Web interface (Flask/Django)
- Mobile app version
- PDF report generation
- Data export to Excel
- Weather integration
- Pest/disease tracking
- Fertilizer management

---

## 📧 Support & Contact

For questions or suggestions, please feel free to contact the developer.

---

## 📄 License

This program is free to use for educational and commercial purposes.

---

## 👨‍💻 Author

Developed with ❤️ for agricultural advancement

---

**Last Updated:** January 2025

**Version:** 1.0.0