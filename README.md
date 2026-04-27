# Panther Hotel Reservation Prototype

This project is a simple prototype hotel reservation system built for the **CIST 1310 Systems Analysis and Design** final project. It demonstrates a full-stack web application using **Flask (Python)** for the backend, **SQLite** for the database, and **Bootstrap** for the frontend.

---

## 📌 Features

### 🏠 Welcome Page
- Links to:
  - **Book a Room**
  - **Manager Page**

### 🛏️ Reservation Page (`/reserve`)
Users can enter:
- Name  
- Check-in date  
- Check-out date  
- Room type (Single, Double, Suite)

The reservation is saved into a SQLite database.

### ✅ Confirmation Page (`/confirm`)
Displays a confirmation message including:
- Guest name  
- Check-in date  
- Check-out date  
- Room type  

### 👨‍💼 Manager Page (`/manager`)
Provides access to the reservation list.

### 📋 Reservation List (`/list`)
Shows all reservations stored in the database in a table format.

---

## 🗂️ Project Structure
