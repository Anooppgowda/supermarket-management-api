# 🛒 Supermarket Management API

A RESTful **Supermarket Management API** built using **FastAPI, Python, MySQL, and SQLAlchemy**. The system manages products, categories, customers, suppliers, sales, billing, stock, and business reports.

The API provides CRUD operations, billing and stock management, reporting features, validation, error handling, and API testing using **Swagger UI and Postman**.

---

## 📌 Project Overview

The Supermarket Management API is designed to simplify supermarket operations through a centralized backend system.

It provides APIs to:

* Manage products and categories
* Manage customers and suppliers
* Create and manage bills
* Calculate sales totals
* Automatically update product stock
* Check low-stock products
* Generate daily sales reports
* Calculate total revenue
* Generate product sales summaries
* Test and validate APIs using Swagger UI and Postman

---

## 👥 Team Members & Responsibilities

| # | Member               | Module                       | Responsibilities                                                            |
| - | -------------------- | ---------------------------- | --------------------------------------------------------------------------- |
| 1 | **Anoop P**          | 🏗️ Project Setup & Database | FastAPI setup, MySQL connection, folder structure, SQLAlchemy configuration |
| 2 | **ARAGONDA NIKHIL**  | 📦 Products & Categories     | Product CRUD, Category CRUD                                                 |
| 3 | **Chintha Gayathri** | 👤 Customers & Suppliers     | Customer CRUD, Supplier CRUD                                                |
| 4 | **Kallam Poojitha**  | 💰 Sales, Billing & Stock    | Create bill, calculate total, update stock, low-stock checking              |
| 5 | **Sheetal**          | 📊 Reports & Testing         | Daily sales report, total revenue, product sales summary, API testing       |

---

## 🛠️ Technologies Used

* **Python**
* **FastAPI**
* **MySQL**
* **SQLAlchemy**
* **Pydantic**
* **Uvicorn**
* **Swagger UI**
* **Postman**
* **Git & GitHub**

---

## 📦 Main Modules

### 1. 🏗️ Project Setup & Database

* FastAPI application setup
* MySQL database connection
* SQLAlchemy configuration
* Database models
* Project folder structure
* Database session management

### 2. 📦 Products & Categories

#### Products

* Create product
* Get all products
* Get product by ID
* Update product
* Delete product

#### Categories

* Create category
* Get all categories
* Get category by ID
* Update category
* Delete category

### 3. 👤 Customers & Suppliers

#### Customers

* Create customer
* Get customers
* Get customer by ID
* Update customer
* Delete customer

#### Suppliers

* Create supplier
* Get suppliers
* Get supplier by ID
* Update supplier
* Delete supplier

### 4. 💰 Sales

* Read Sales,
* Create New Sale, 
* Read Low Stock Products, Read Sale

### 5. 📊 Reports & Testing

#### Reports

* Daily sales report
* Total revenue report
* Product sales summary
* Sales analysis

#### Testing

* API testing using Swagger UI
* API testing using Postman
* Request and response validation
* Status code verification
* Error response testing

---

## 📁 Project Structure


supermarket-management-api/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── products.py
│   │       ├── categories.py
│   │       ├── customers.py
│   │       ├── suppliers.py
│   │       ├── sales.py
│   │       ├── billing.py
│   │       └── reports.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── exceptions.py
│   │
│   ├── crud/
│   │   ├── products.py
│   │   ├── categories.py
│   │   ├── customers.py
│   │   ├── suppliers.py
│   │   ├── sales.py
│   │   └── reports.py
│   │
│   ├── db/
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── product.py
│   │   ├── category.py
│   │   ├── customer.py
│   │   ├── supplier.py
│   │   ├── sale.py
│   │   └── bill.py
│   │
│   ├── schemas/
│   │   ├── product.py
│   │   ├── category.py
│   │   ├── customer.py
│   │   ├── supplier.py
│   │   ├── sale.py
│   │   └── report.py
│   │
│   └── main.py
│
├── tests/
│   └── ...
│
├── .gitignore
├── requirements.txt
└── README.md


---

## ▶️ Run the Project

### 1. Activate Virtual Environment

venv\Scripts\activate


### 2. Install Dependencies

pip install -r requirements.txt


### 3. Start the FastAPI Server


uvicorn app.main:app --reload


The application will run at:

http://127.0.0.1:8000

---

### ReDoc

http://127.0.0.1:8000/redoc

---

## 🧪 API Testing

The APIs are tested using **Swagger UI and Postman**.

### Swagger UI Testing

* Functional testing
* Request validation
* Response verification
* Error testing
* Status code verification

### Postman Testing

* GET requests
* POST requests
* PUT requests
* DELETE requests
* Request body testing
* Response validation
* Error response testing

---

## 🎯 Project Objectives

The main objectives of this project are:

1. Build a supermarket backend using FastAPI.
2. Integrate the application with MySQL.
3. Implement CRUD operations for supermarket entities.
4. Automate billing and stock updates.
5. Provide sales and revenue reports.
6. Implement validation and error handling.
7. Test APIs using Swagger UI and Postman.
8. Maintain a structured and scalable backend project.

