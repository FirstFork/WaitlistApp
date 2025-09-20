# WaitlistApp

A full-stack waitlist application built with Django (backend) and Next.js (frontend) that manages beta users and core user registration.

## Project Structure

```
WaitlistApp/
├── backend/           # Django REST API
│   ├── waitlist/      # Main app with models, views, URLs
│   ├── waitlist_api/  # Project settings
│   └── manage.py      # Django management script
├── frontend/          # Next.js React application
│   ├── src/app/       # App router pages and components
│   ├── public/        # Static assets
│   └── package.json   # Node.js dependencies
└── README.md          # This file
```

## Prerequisites

- **Python 3.13+** (for Django backend)
- **Node.js 18+** (for Next.js frontend)
- **SQL Server** (Azure SQL Database configured)

## Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd WaitlistApp
```

### 2. Backend Setup (Django)

Navigate to the backend directory:

```bash
cd backend
```

Install Python dependencies:

```bash
pip install django djangorestframework django-mssql
```

Configure your database connection in `waitlist_api/settings.py` (credentials should be updated as needed).

Run migrations:

```bash
python manage.py migrate --fake-initial
```

Start the Django development server:

```bash
python manage.py runserver 8000
```

The backend API will be available at `http://localhost:8000`

### 3. Frontend Setup (Next.js)

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install Node.js dependencies:

```bash
npm install
```

Start the Next.js development server:

```bash
npm run dev
```

The frontend application will be available at `http://localhost:3000`

## API Endpoints

### Backend API (`http://localhost:8000`)

- **GET** `/api/beta-users/` - Retrieve all beta users
- **POST** `/api/auth/register/` - Register a new core user

#### Example: Get Beta Users

```bash
curl -X GET http://localhost:8000/api/beta-users/
```

Response:
```json
{
  "success": true,
  "count": 2,
  "users": [
    {
      "id": "user-123",
      "email": "user@example.com",
      "full_name": "John Doe"
    }
  ],
  "message": "Found 2 beta users"
}
```

#### Example: Register User

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "user_name": "johndoe",
    "email": "john@example.com",
    "password": "securepassword123",
    "full_name": "John Doe",
    "domain": "example.com",
    "time_zone": "UTC",
    "roles": "viewer"
  }'
```

## Database Models

### Core Models

- **TilerCoreUser**: Main user accounts with authentication
- **BetaUser**: Waitlist/beta program participants

### Additional Models

The application includes models for accessing existing database tables:
- **AspNetUsers**: ASP.NET Identity users
- **TilerEvents**: Calendar events
- **Locations**: User locations
- **AccessControlGroups**: Permission management

## Frontend Features

- **Beta Users Table**: Displays all beta users with names and emails
- **Responsive Design**: Built with Tailwind CSS
- **Error Handling**: Shows loading states and error messages
- **API Integration**: Fetches data from Django backend

## Development

### Backend Development

- Models are located in `backend/waitlist/models.py`
- API views are in `backend/waitlist/views.py`
- URL routing in `backend/waitlist/urls.py`
- All models use `managed = False` to work with existing database tables

### Frontend Development

- Main page component: `frontend/src/app/page.tsx`
- Styled with Tailwind CSS utility classes
- Uses React hooks for state management and API calls

## Database Connection

The application connects to an existing Azure SQL Database. The database contains production data from a Tiler application with 70+ tables. Only essential tables are exposed through Django models.

## Troubleshooting

### Backend Issues

- **Database connection errors**: Ensure your IP is whitelisted in Azure SQL firewall
- **Migration errors**: Use `--fake-initial` flag since tables already exist
- **Import errors**: Verify all dependencies are installed with pip

### Frontend Issues

- **API connection errors**: Ensure backend server is running on port 8000
- **Build errors**: Run `npm install` to ensure all dependencies are installed
- **CORS issues**: Backend is configured to allow frontend requests

## Quick Start Commands

### Start Both Servers

Backend:
```bash
cd backend && python manage.py runserver 8000
```

Frontend (in a new terminal):
```bash
cd frontend && npm run dev
```

Then visit `http://localhost:3000` to see the application.

## Contributing

1. Make changes to the appropriate directory (backend or frontend)
2. Test your changes locally
3. Ensure both servers start without errors
4. Submit a pull request with a clear description

## License

[Add your license here]