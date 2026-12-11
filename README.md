# Flask API

A Flask REST API for managing products, customers, employees, and transactions, with a small React frontend for managing products.

## Requirements

- Python 3.11 or newer
- MySQL server
- Node.js and npm

## Run locally

Run the API and frontend in separate terminals from the repository root.

### 1. Create a MySQL database

Start your MySQL server, then create a database for the app. For example:

```sql
CREATE DATABASE flask_api;
```

The configured MySQL user must be able to connect to this database and create and modify tables.

### 2. Configure the database connection

Copy the example environment file and edit the values for your MySQL setup:

```sh
cp .env.example .env
```

Set these values in `.env`:

```dotenv
DB_USER=your_mysql_user
DB_PASSWORD=your_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=flask_api
```

### 3. Install Python dependencies

From the repository root:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1` instead.

### 4. Start the Flask API

In the first terminal, from the repository root:

```sh
cd backend
../.venv/bin/python main.py
```

On Windows PowerShell, use `..\.venv\Scripts\python.exe main.py` in place of `../.venv/bin/python`. The API runs at <http://127.0.0.1:5000>. On startup, it creates any missing tables in the configured database.

### 5. Install and start the frontend

Open a second terminal at the repository root:

```sh
cd frontend
npm ci
npm run dev
```

Open the local URL printed by Vite (typically <http://localhost:5173>). The frontend calls the API at `http://127.0.0.1:5000`.

## Verify the API

With the API running, open <http://127.0.0.1:5000/> or check an API endpoint:

```sh
curl http://127.0.0.1:5000/products
curl http://127.0.0.1:5000/customers
curl http://127.0.0.1:5000/employees
curl http://127.0.0.1:5000/transactions
```

The API routes and schemas are described in [`swagger.yaml`](swagger.yaml). The React frontend currently provides product listing and create, update, and delete actions; API routes also support customer, employee, and transaction operations.

## Troubleshooting

- **Database connection errors:** Check that MySQL is running, the database exists, and the `.env` values and database permissions are correct.
- **Frontend cannot reach the API:** Keep the Flask API running at `127.0.0.1:5000`; the frontend uses that address directly.
- **Missing Python modules:** Activate the virtual environment and rerun `python -m pip install -r requirements.txt`.
- **Missing npm packages:** Run `npm ci` from the `frontend` directory.

``` -
.
├── backend
│   ├── configs
│   │   └── config.py
│   ├── main.py
│   ├── models
│   │   ├── Customer.py
│   │   ├── Employee.py
│   │   ├── Product.py
│   │   └── Transaction.py
│   └── routes
│       ├── customers.py
│       ├── employees.py
│       ├── products.py
│       └── transactions.py
├── frontend
│   ├── eslint.config.js
│   ├── index.html
│   ├── package-lock.json
│   ├── package.json
│   ├── public
│   ├── src
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── components
│   │   │   ├── forms
│   │   │   │   └── ProductForm.jsx
│   │   │   └── ProductList.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   └── vite.config.js
├── LICENSE
├── main.py
├── pyproject.toml
├── README.md
├── requirements.in
├── requirements.txt
├── setup_env.sh
├── start.sh
├── swagger.yaml
├── t.txt
├── templates
│   └── header.html
└── tests

12 directories, 32 files

```
