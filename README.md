# 🧪 OrangeHRM End-to-End Test Automation Framework

## 📌 Overview

This project is a **UI test automation framework** built for the OrangeHRM application using **Python, Selenium WebDriver, and Pytest**.

It follows the **Page Object Model (POM)** design pattern to ensure scalability, maintainability, and clean code structure.

---

## 🚀 Tech Stack

* Python
* Selenium WebDriver
* Pytest
* Page Object Model (POM)

---

## 📂 Project Structure

```
AUTOMATION-FRAMEWORK/
│
├── config/              # Configuration files (URL, browser)
├── pages/               # Page Object classes
├── tests/               # Test cases
├── utils/               # Helper utilities
├── reports/             # Test reports
├── screenshots/         # Failure screenshots
│
├── conftest.py          # Fixtures setup
├── pytest.ini           # Pytest configuration
├── requirements.txt     # Dependencies
└── README.md
```

---

## ✅ Test Scenarios Covered

### 🔐 Login Module

* TC_01: Valid Login
* TC_02: Invalid Login
* TC_03: Empty Fields (planned)

---

## 🧪 How to Run Tests

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Run tests

```
pytest --html=reports/report.html
```

---

## 📊 Reports

* HTML reports are generated inside the `reports/` folder
* Screenshots are captured on failure

---

## 🎯 Key Features

* Page Object Model (POM) design
* Explicit waits for stability
* Reusable BasePage methods
* Config-driven execution
* Screenshot capture on failure

---

## 🔮 Future Enhancements

* Add Dashboard, PIM, Leave modules
* Integrate logging
* Add CI/CD pipeline (GitHub Actions)
* Cross-browser testing support

---

## 👨‍💻 Author

**Ibad Ur Rehman**


**Haris Muzaffar**
