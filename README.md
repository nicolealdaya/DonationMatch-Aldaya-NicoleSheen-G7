# DonationMatch

DonationMatch is a Django web application that connects donors and organizations by matching available donation items with community organizations that need them.

**Tagline:** Give What You Have. Match What They Need.

## Project Development Versions

### PD1 – Account Feature

The first development phase focused on user account management and authentication.

- User registration and login.
- Donor and Organization account roles.
- Registration form validation.
- Unique username and email validation.
- Secure password handling using Django password hashing.
- User logout functionality.
- Role-based dashboard access.
- User profile management.

### PD2 – Core Feature Vertical Slice

The second development phase focused on the main donation and request management features.

- Donors can create, view, edit, and delete donation posts.
- Organizations can create, view, edit, and delete donation requests.
- Users can manage their own posts through the My Posts page.
- Users can explore available donations and requests.
- Search and category filtering.
- Donation and request matching based on categories.
- Unified dashboard for donors and organizations.
- Donation and request statistics.

### PD3 – Hardening of Core Features

The third development phase focused on improving the reliability, security, validation, and error handling of existing features.

- Server-side form validation.
- Clear success and error messages.
- Custom 404 and 500 error pages.
- Login-required protection for core features.
- Role-based access control.
- Ownership protection for donation posts and requests.
- CSRF protection on POST forms.
- POST-only update and delete operations.
- Database integrity using model constraints and validators.
- Transaction handling for multi-step registration.
- Optimized database queries using Django ORM.
- Delete confirmation prompts.
- Automated Django tests for validation, authentication, and access control.

## Core Features

### 1. Account Management

- User registration.
- User login and logout.
- Donor and Organization roles.
- User profile management.
- Password security through Django authentication.

### 2. Donation and Request Management

- Donors can create and manage donation posts.
- Organizations can create and manage donation requests.
- Users can edit and delete only their own posts.
- Quantity validation.
- Donation and request status management.

### 3. Explore

- View available donations and requests.
- Search for donation items and requests.
- Filter posts by category.
- View active donation and request posts.

### 4. Dashboard and Analytics

- Unified dashboard for donors and organizations.
- Donation and request statistics.
- Possible donation matches based on categories.
- Latest matching opportunities.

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

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory and add the following variables using your own Supabase credentials:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=your-database-name
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=your-database-host
DB_PORT=5432
```

**Note:** Use your actual Supabase PostgreSQL credentials. Never upload your `.env` file or expose your database password.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Automated Testing

DonationMatch includes automated Django test cases for checking core features, validation, authentication, and access control.

### Run All Tests

Execute the following command from the project root directory:

```bash
python manage.py test
```

### Test Coverage

The automated tests cover:

- Valid registration input.
- Invalid registration input.
- Login functionality.
- Login-required access.
- Donation and request functionality.
- Form validation.
- Access control.
- Protection against accessing another user's records.

A successful test run should display:

```text
Ran 11 tests
OK
```

The number of tests may increase as additional test cases are added.

## Application Pages

| Page | URL |
|---|---|

| Login | http://127.0.0.1:8000/login/ |
| Register | http://127.0.0.1:8000/register/ |
| Dashboard | http://127.0.0.1:8000/dashboard/ |
| Explore | http://127.0.0.1:8000/explore/ |
| Create Post | http://127.0.0.1:8000/posts/create/ |
| My Posts | http://127.0.0.1:8000/posts/mine/ |
| Profile | http://127.0.0.1:8000/profile/ |

## Database

DonationMatch uses PostgreSQL through Supabase for database storage.

Database credentials are configured through environment variables in the `.env` file.

The application uses Django ORM for database operations and model relationships to maintain data integrity.

## Security and Data Integrity

- Environment variables are stored in `.env`.
- `.env` is excluded from Git using `.gitignore`.
- Django password hashing is used for user passwords.
- CSRF protection is enabled on POST forms.
- Login is required for protected core features.
- Role-based access checks are performed in the views.
- Users are restricted to managing their own donation posts and requests.
- Update and delete operations use POST requests.
- Server-side validation is applied to core forms.
- Model constraints and validators help prevent invalid records.
- Transaction handling protects multi-step registration.
- Custom 404 and 500 error pages handle unexpected requests and server errors.
- Django ORM is used for database operations.

## GitHub Repository

**Repository:** [DonationMatch – Aldaya Nicole Sheen](https://github.com/nicolealdaya/DonationMatch-Aldaya-NicoleSheen-G7)

The project uses the following branching workflow:

- `main` – Stable code.
- `develop` – Integration branch.
- Work branches – Used for feature development, bug fixes, hardening, and testing.

Changes are integrated through Pull Requests.

## Project Information

**Project Name:** DonationMatch  
**Developed by:** Nicole Sheen P. Aldaya  
**Course:** BS Information Technology  
**Year Level:** Third Year  
**School:** Cebu Institute of Technology – University  
**Subject:** Information Management 2