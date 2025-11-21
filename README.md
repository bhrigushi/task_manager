

\# Task Manager (Python + Tkinter + MySQL)



This is a simple Python Task Manager application built using Tkinter for GUI and MySQL for database storage.



\## Features

\- Add tasks

\- Update tasks

\- Delete tasks

\- View all tasks

\- Modular code (db, gui, logic, main.py)



\## Requirements

Install MySQL connector:



\## Database Setup

Run these queries to create the database and table:

CREATE DATABASE taskdb;

USE taskdb;



CREATE TABLE tasks(

id INT AUTO\_INCREMENT PRIMARY KEY,

title VARCHAR(255),

description TEXT

);



\## How to Run

python main.py



\## Demo Video

https://drive.google.com/file/d/1pNPcst_cAHObWXNPKNX297OfGkBeqeno/view?usp=drive_link






