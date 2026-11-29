# DonationMatch

DonationMatch is a Django web application that connects donors and organizations by matching donation posts with donation requests.

## Core Features

### Donation and Request Management

- Donors can create, view, edit, and delete donation posts.
- Organizations can create, view, edit, and delete donation requests.
- Users can manage their own posts through the **My Posts** page.
- Users can explore available donations and requests.
- Search and category filtering are available.
- Role-based access and ownership protection are implemented.

### Dashboard and Analytics

- Unified dashboard for donors and organizations.
- Donation and request statistics.
- Possible donation matches based on categories.
- Latest matching opportunities.

### Standard Features

- User registration and login.
- Donor and organization accounts.
- Role-based dashboards.
- User profile management.
- Logout functionality.

## Technologies Used

- Python 3.15.2
- Django 6.1.3
- PostgreSQL (Supabase)
- HTML
- CSS
- JavaScript
- psycopg
- python-dotenv

## Requirements

- Python 3.15.2
- Git
- Supabase PostgreSQL database
- pip

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nicolealdaya/DonationMatch-Aldaya-NicoleSheen-G7.git
cd DonationMatch-Aldaya-NicoleSheen-G7
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

```bash
.\venv\Scripts\Activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory and add the following variables using your own credentials:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=your-database-name
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=your-database-host
DB_PORT=5432
```

> **Note:** Use your actual Supabase PostgreSQL credentials. Never upload your `.env` file or expose your database password.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

## Application Pages

After starting the development server, access the following pages:

| Page | URL |
|------|-----|
| Application | http://127.0.0.1:8000/ |
| Login | http://127.0.0.1:8000/login/ |
| Register | http://127.0.0.1:8000/register/ |
| Dashboard | http://127.0.0.1:8000/dashboard/ |
| Explore | http://127.0.0.1:8000/explore/ |
| Create Post | http://127.0.0.1:8000/posts/create/ |
| My Posts | http://127.0.0.1:8000/posts/mine/ |
| Profile | http://127.0.0.1:8000/profile/ |

## Database

DonationMatch uses Supabase PostgreSQL for database storage. Database credentials are configured through environment variables in the `.env` file.

## Security

- Environment variables are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- Users are restricted to managing their own donation posts and requests.

## Project

DonationMatch is developed as an academic project for Information Management 2.
