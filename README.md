# 🤖 Product Registration Automation — Python + PyAutoGUI

Process automation project developed in **Python**, with the goal of automating product registration in a web system from a database in CSV format.

The project simulates a common situation within companies: a large amount of information needs to be manually registered in a system, making the process repetitive, time-consuming and prone to human errors.

During development, an automation was created capable of opening the browser, accessing the system, logging in, loading a product database and automatically filling in the registration fields, using mouse and keyboard interaction through the **PyAutoGUI** library.

The solution applies concepts of task automation, data manipulation and integration between a structured database and an external application, following a flow similar to that used in RPA (**Robotic Process Automation**) processes.

This project is part of my evolution in the technology field, exploring Python applied to real productivity and process automation problems.

---

## 🖼️ Project Preview

![Registration Automation](imagens/automacao.gif)

---

# 🎯 Goal

Automate the product registration process in a web system, eliminating the need to manually fill in each record.

The main goal was to develop a solution capable of:

* Automatically opening the browser
* Accessing the registration system
* Logging in
* Reading information from a database
* Automatically filling in the fields
* Submitting the records to the system

The automation reduces the time spent on repetitive tasks and demonstrates how Python can be used to optimize operational processes.

---

# 🗂️ Database structure

The automation uses a file:

`produtos.csv`

With information about the products that will be registered in the system.

Main fields used:

| Field            | Description                       |
| ---------------- | ------------------------------- |
| `codigo`         | Product identifier code         |
| `marca`          | Product brand                   |
| `tipo`           | Product type                    |
| `categoria`      | Product category                |
| `preco_unitario` | Product sale value              |
| `custo`          | Product cost                    |
| `obs`            | Additional observations         |

---

# ⚙️ How the automation works

The process was divided into steps to organize the automation flow.

## 🌐 Opening and accessing the system

The first step performs:

* Opening the Microsoft Edge browser
* Accessing the system address
* Waiting for the page to load

---

## 🔐 Login process

The automation automatically fills in the credentials:

* Username
* Password
* Access confirmation

Using keyboard commands through PyAutoGUI.

---

## 📄 Reading the product database

After accessing the system, the CSV file is loaded using the Pandas library.

Example of the flow:

```
CSV file
      ↓
Pandas
      ↓
Reading the records
      ↓
Automatic filling
```

---

## 🖱️ Automatic product registration

For each row in the database, the automation:

* Selects the form fields
* Enters the product code
* Fills in brand and category
* Adds price and cost values
* Enters observations when available
* Submits the registration

The entire process is performed automatically without the need for manual intervention.

---

# 🧠 Handling applied

During development, some precautions were applied to improve execution:

### ⏱️ Speed control

Pause control between actions was used to prevent the system from receiving commands before fully loading.

### 🛡️ Automation safety

PyAutoGUI has a **FailSafe** safety mechanism, allowing execution to be interrupted by moving the mouse to the top-left corner of the screen.

### 🔎 Handling empty values

Fields without information were checked before filling, avoiding entering invalid values into the system.

---

# 🛠️ Techniques and resources used

* Python
* PyAutoGUI
* Pandas
* CSV file manipulation
* Mouse and keyboard automation
* Repetitive process automation
* Flow control with loops
* Data reading and processing
* RPA (Robotic Process Automation)

---

# 🎥 Demonstration

Watch the full operation of the automation:

https://youtu.be/8ZJDE36UZGQ

---

# 📁 Repository structure

```
├── README.md
├── codigo.py
├── produtos.csv
└── imagens/
    └── automacao.gif
```

---

# 🚀 How to run

1. Clone or download the repository

2. Install the dependencies:

```bash
pip install pyautogui pandas
```

3. Adjust the path of the `produtos.csv` file

4. Run the file:

```bash
python codigo.py
```

5. Wait for the automation to perform the process automatically.

---

# 📌 Notes

As it uses automation based on a graphical interface, its operation depends on some factors:

* Screen resolution
* Position of the elements on the page
* System loading time
* Changes in the application's layout

In professional environments, this type of automation can be evolved using APIs, Selenium, Playwright or specific RPA tools.

---

# 👤 About me

I am transitioning careers into the technology field, seeking to develop practical projects involving data, automation and development.

This project represents an important stage in my learning, applying Python to solve a real problem: reducing repetitive tasks and increasing process efficiency.

My goal is to continue evolving in data analysis, automation and development, creating increasingly complete solutions.

* LinkedIn: [linkedin.com/in/gabriel-almeida-258453364](https://www.linkedin.com/in/gabriel-almeida-258453364)
* GitHub: [github.com/GabrielJalmeida](https://github.com/GabrielJalmeida)
