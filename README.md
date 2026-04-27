# Secure Payment API

This project is a **Secure Web-based API** built using the Django REST Framework. It is designed to handle **Secure Transactions** alongside standard **Best Security Practices**, ensuring strict data protection hierarchies for sensitive financial datasets.

### Features
- **Data Encryption (Fernet):** Implements an AES-like symmetric encryption schema with python's `cryptography` library to safely store raw credit card numbers.
- **Argon2 Password Hashing:** Replaces Django's default PBKDF2 hashing algorithm with the highly robust Argon2 parameter settings.
- **Rate Limiting:** Protects exposed endpoints from distributed or localized brute-force attempts via `django-ratelimit`.
- **Warning Log Streams:** Actively observes server behavior and pushes security alerts/brute force warnings to an isolated log stream locally.

## Guide To Run
To run the system locally, do the following.
> - **Clone this repository** or download it as a **ZIP file.**
> - When cloning the repository, follow these steps.

### 1. Install Python
- You can get it from here. [Python.org](https://www.python.org/)

### 2. Setting up the Backend
Navigate to the directory and configure the environment:

```bash
# Navigate to the correct directory containing manage.py
cd Secure-Payment-API

# (Optional but recommended) Create and activate a virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate

# Install the required frameworks for this project
pip install django djangorestframework argon2-cffi cryptography django-ratelimit

# Run the database migrations to set up the SQLite tables
python manage.py migrate

# Start the development server
python manage.py runserver
```

The server should now be running.

### 3. Available Endpoints
You can utilize endpoints via API consumers like **Postman** referencing localhost (`http://127.0.0.1:8000/`) :

- **Ratelimited Authentication View:** `POST /api/login/` - Demonstrates security features preventing malicious bots from spamming arbitrary authentication parameters. 
- **Payment Creation View:** `POST /api/payment/` - A protected endpoint verifying Fernet symmetric data encryption by accepting and safeguarding JSON card numbers.

### Acknowledgment
We are grateful to our instructors for their guidance and support throughout the development of this project.

This work reflects my learning journey as a programmer.

## Disclaimer 
<div align="center"> 
  I do not own the names, information or references included in this project they are used purely as placeholders. <br> 
  All trademarks, service marks, trade names, and other intellectual property rights belong to their respective owners.  <br><br>

  Made with 💗 by <a href="https://github.com/lurxdel"><strong>Lurxdel</strong></a>
</div>
