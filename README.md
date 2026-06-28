# Inventory Management System

A MySQL-backed command-line application for managing product inventory with full CRUD support, data validation, and an interactive menu-driven interface — built entirely in Python.

---

## Overview

This tool connects to a local MySQL database and provides a structured interface for managing a product master table. It supports inserting new products, searching by name or fetching all records, updating individual fields, and deleting entries — all with built-in validation to maintain data integrity.

---

## Features

- **Full CRUD Operations** — Insert, Search, Update, and Delete records from the `product_master` table
- **Auto Serial Number Generation** — Automatically calculates the next `Sr_no` by querying the current maximum
- **Uniqueness Enforcement** — Pre-insert checks prevent duplicate product entries
- **Existence Validation** — All update and delete operations verify the record exists before executing
- **Column-Level Updates** — Supports targeted updates across 8 distinct product fields without overwriting unrelated data
- **Interactive CLI Menu** — Simple numbered menu system guides users through all operations without any technical knowledge required
- **Safe Exit Handling** — Clean program exit with cursor and connection closure

---

## Product Fields

| Field | Description |
|---|---|
| `Sr_no` | Auto-generated serial number (Primary Key) |
| `Product` | Unique product identifier |
| `Pro_name` | Full product name |
| `Category` | Product category |
| `Unit_price` | Price per unit |
| `Pro_description` | Product description |
| `Launch_date` | Date of product launch (YYYY-MM-DD) |
| `Company` | Brand or manufacturer name |
| `Made_In` | Country of manufacture |

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| MySQL | Relational database backend |
| mysql-connector-python | Python–MySQL connectivity |
| SQL (DDL/DML) | Schema definition and data operations |
| CLI | User interaction interface |

---

## Database Setup

1. Create the database and table in MySQL:

```sql
CREATE DATABASE Inventory;

USE Inventory;

CREATE TABLE product_master (
    Sr_no INT PRIMARY KEY,
    Product VARCHAR(100) UNIQUE,
    Pro_name VARCHAR(150),
    Category VARCHAR(100),
    Unit_price FLOAT,
    Pro_description TEXT,
    Launch_date DATE,
    Company VARCHAR(100),
    Made_In VARCHAR(100)
);
```

2. Update the connection credentials in `InventoryDBhandling.py`:

```python
DB = con.connect(
    host="127.0.0.1",
    user="your_username",
    password="your_password"
)
```

---

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/inventory-management-system.git
cd inventory-management-system

# Install the required dependency
pip install mysql-connector-python
```

---

## Usage

```bash
python InventoryDBhandling.py
```

On launch, you will see:

```
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
DB is Connected
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
What do you want to do...
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
(1. INSERTION)
(2. SEARCH)
(3. UPDATION)
(4. DELETION)
(5. EXIT/CLOSE)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
:- 
```

---

## Project Structure

```
inventory-management-system/
│
├── InventoryDBhandling.py   # Main application file
└── README.md                # Project documentation
```

---

## Author

**Khan Tahir Arshad**
- GitHub: [github.com/your-username](https://github.com/your-username)
- Email: tahir.khan.shahla@gmail.com
