\# 🛒 Online Shopping System



A full-stack e-commerce web application developed using \*\*Python and Django\*\*. The platform provides an online shopping experience with product browsing, shopping cart management, user authentication, and payment integration.



\## 📌 Project Overview



The Online Shopping System is designed to simplify the online shopping process by providing a web-based platform where customers can explore products, manage their shopping carts, and proceed through the purchasing process.



The application uses Django for backend development, SQLite for database management, and frontend technologies to deliver an interactive user interface.



\## ✨ Key Features



\- \*\*Product Management:\*\* Browse products with images and product details.

\- \*\*Shopping Cart:\*\* Add products to the cart and manage selected items.

\- \*\*User Authentication:\*\* User account and login functionality.

\- \*\*Payment Integration:\*\* Razorpay integration for online payment processing.

\- \*\*Email Functionality:\*\* Email configuration for application communication.

\- \*\*Database Management:\*\* Store and manage application data using SQLite.

\- \*\*Dynamic Web Pages:\*\* Django templates for rendering application content.



\## 🛠️ Technology Stack



| Category | Technologies |

|---|---|

| Backend | Python, Django |

| Frontend | HTML, CSS, JavaScript |

| Database | SQLite |

| Payment Gateway | Razorpay |

| Rich Text Editor | CKEditor |

| Version Control | Git, GitHub |



\## 📂 Project Structure



```text

Online-Shopping-System/

│

├── E\_shop/

│   ├── settings.py

│   ├── urls.py

│   ├── views.py

│   └── wsgi.py

│

├── store\_app/

│   ├── models.py

│   ├── views.py

│   ├── admin.py

│   └── migrations/

│

├── templates/

├── static/

├── Product\_image/

├── Product\_images/

├── db.sqlite3

├── manage.py

├── requirements.txt

├── .gitignore

└── README.md

```



\## ⚙️ Installation and Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/nikitajadhav-01/Online-Shopping-System.git

```



\### 2. Navigate to the Project Directory



```bash

cd Online-Shopping-System

```



\### 3. Create a Virtual Environment



```bash

python -m venv venv

```



\### 4. Activate the Environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 5. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 6. Configure Environment Variables



Configure the following settings before using payment and email functionality:



\- `DJANGO\_SECRET\_KEY`

\- `DJANGO\_DEBUG`

\- `DJANGO\_ALLOWED\_HOSTS`

\- `RAZORPAY\_KEY\_ID`

\- `RAZORPAY\_KEY\_SECRET`

\- `EMAIL\_HOST\_USER`

\- `EMAIL\_HOST\_PASSWORD`



Never commit actual credentials or secret keys to GitHub.



\### 7. Apply Database Migrations



```bash

python manage.py migrate

```



\### 8. Run the Development Server



```bash

python manage.py runserver

```



Open the application in your browser:



`http://127.0.0.1:8000/`



\## 🔐 Security Considerations



\- Sensitive credentials should be stored in environment variables.

\- Debug mode should be disabled in production.

\- Production deployments should use HTTPS.

\- Payment credentials must be kept private.



\## 🚀 Future Improvements



\- Order history and order tracking.

\- Product search, filtering, and sorting.

\- Product reviews and ratings.

\- Improved responsive user interface.

\- Deployment to a production hosting platform.



\## 👩‍💻 Developer



\*\*Nikita Jadhav\*\*



GitHub: \[nikitajadhav-01](https://github.com/nikitajadhav-01)



\## 📄 License



This project is available for educational and portfolio purposes.

