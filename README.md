# DonationMatch

**Give What You Have. Match What They Need.**

DonationMatch is a web-based donation platform that connects donors with organizations that need donations. It allows donors to share available items and organizations to post requests for needed items.

## Project Information

- **Project Name:** DonationMatch
- **Student:** Nicole Sheen P. Aldaya
- **Course:** BS Information Technology
- **Year Level:** Third Year
- **Section:** G7
- **School:** Cebu Institute of Technology–University
- **Development Framework:** Django

## Project Links

- **Live Application:** https://donationmatch-aldaya-nicolesheen-g7.onrender.com/login/
- **GitHub Repository:** https://github.com/nicolealdaya/DonationMatch-Aldaya-NicoleSheen-G7

## Project Overview

DonationMatch aims to make donation coordination easier by providing a platform where donors can post available items and organizations can request items they need.

The system has two user roles:

- **Donor:** Can create, view, edit, and manage donation posts.
- **Organization:** Can create, view, edit, and manage donation requests.

Users can also explore available donations and requests and view possible matches based on item categories.

## Features

### Account Management
- User registration and login
- Role-based access for Donors and Organizations
- User profile management
- Secure logout

### Dashboard
- Role-aware dashboard
- Total Donations
- Total Requests
- Possible Matches
- Category statistics
- Latest Possible Matches

### Donation and Request Management
- Create donation posts and requests
- View and manage personal posts
- Edit existing posts
- Update post status
- Delete posts
- Form validation and error messages
- Ownership-based access control

### Explore
- Browse donation posts and requests
- Search available posts
- Filter posts by category
- View contact information
- Identify possible matches based on categories

### Security and Error Handling
- Login-required pages
- Role and ownership verification
- CSRF protection
- Form validation
- Custom 404 and 500 error pages
- Secure production configuration

## Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript, Django Templates |
| Database | PostgreSQL through Supabase |
| Deployment | Render |
| Application Server | Gunicorn |
| Static Files | WhiteNoise |
| Version Control | Git and GitHub |
| Code Editor | Visual Studio Code |

## Application Pages

| Page | URL |
|---|---|
| Login | `/login/` |
| Register | `/register/` |
| Dashboard | `/dashboard/` |
| Explore | `/explore/` |
| Create Post | `/posts/create/` |
| My Posts | `/posts/mine/` |
| Profile | `/profile/` |

## Local Installation and Setup

### Requirements

- Python
- Git
- PostgreSQL database or Supabase PostgreSQL connection
- Visual Studio Code or another code editor

### 1. Clone the Repository

```bash
git clone https://github.com/nicolealdaya/DonationMatch-Aldaya-NicoleSheen-G7.git
cd DonationMatch-Aldaya-NicoleSheen-G7
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the required environment variables using your own database credentials:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=

DB_NAME=your-database-name
DB_USER=your-database-username
DB_PASSWORD=your-database-password
DB_HOST=your-database-host
DB_PORT=5432
```

**Important:** Do not commit your `.env` file or share actual database credentials and secret keys.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/login/
```

## Automated Testing

The project includes automated tests for important system features, including:

- Authentication and access control
- User roles and permissions
- Donation and request management
- Ownership verification
- Form validation
- Explore functionality

To run the automated test suite:

```bash
python manage.py test
```

**Latest recorded test result:** 12 tests passed.

The recorded test result was obtained in the local development environment.

## Live Test Accounts

The following accounts are provided for testing the deployed application.

| Role | Username | Password |
|---|---|---|
| Donor | `bheaabella` | `5Zi7c!qQ4CfikJV` |
| Organization | `leochristian` | `A@yKsSydpq9X!A4` |

**Note:** These are test-only accounts intended for project evaluation. Do not use personal accounts or personal passwords as public test credentials.

## Deployment

DonationMatch is deployed using **Render** and uses **Supabase PostgreSQL** as its database.

### Production Configuration

The deployed application uses the following configuration:

- `DEBUG=False`
- Production `SECRET_KEY` configured through Render environment variables
- PostgreSQL database hosted on Supabase
- Gunicorn as the application server
- WhiteNoise for static file serving
- Environment variables for database credentials and production settings
- HTTPS through the Render deployment domain

### Render Build Command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

### Render Start Command

```bash
gunicorn donationmatch.wsgi:application
```

### Required Environment Variables

Configure the following environment variables in the Render service settings:

```text
SECRET_KEY
DEBUG
ALLOWED_HOSTS
CSRF_TRUSTED_ORIGINS
DB_NAME
DB_USER
DB_PASSWORD
DB_HOST
DB_PORT
```

Do not put actual secret values in this README or in the GitHub repository.

### Deployment Steps

1. Push the approved production code to the `main` branch.
2. Connect the GitHub repository to Render.
3. Select the `main` branch for deployment.
4. Configure the required environment variables in Render.
5. Set the build command and start command.
6. Deploy the application.
7. Verify the deployment and test the application through its public HTTPS URL.

## Database

DonationMatch uses PostgreSQL through Supabase.

The database stores information related to:

- User accounts
- Organizations
- Categories
- Donations
- Requests

Django migrations are used to manage database structure changes.

## Security

The application implements security measures such as:

- Environment-based configuration
- Password handling through Django authentication
- CSRF protection
- Login-required views
- Role-based access restrictions
- Ownership verification for user-managed posts
- Production settings with `DEBUG=False`
- HTTPS deployment

Sensitive information such as database passwords and secret keys must remain in environment variables and must not be committed to the repository.

## Project Development

The project was developed incrementally through the following development stages:

- **PD1 – Account Feature:** User registration, login, and account management.
- **PD2 – Core Feature (Vertical Slice):** Donation and request management, database integration, and role-aware functionality.
- **PD3 – Hardening:** Validation, security, access control, error handling, and automated testing.
- **PD4 – Deployment and Documentation:** Public deployment, production configuration, testing, and final Software Requirements Specification (SRS).

## Documentation

The final Software Requirements Specification is available in the `docs` folder:

```text
docs/DonationMatch-Aldaya-NicoleSheen-G7-SRS.pdf
```

## Repository

GitHub: https://github.com/nicolealdaya/DonationMatch-Aldaya-NicoleSheen-G7

**DonationMatch — Give What You Have. Match What They Need.**