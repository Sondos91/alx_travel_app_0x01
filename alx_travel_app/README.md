# ALX Travel App API

A Django REST Framework API for managing travel listings and bookings.

## Features

- **Listings Management**: CRUD operations for travel listings
- **Bookings Management**: CRUD operations for travel bookings
- **Swagger Documentation**: Auto-generated API documentation
- **RESTful API**: Follows REST conventions

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r alx_travel_app/requirement.txt
   ```

2. **Environment Variables**:
   Create a `.env` file in the project root with:
   ```
   DB_NAME=your_database_name
   DB_USER=your_database_user
   DB_PASSWORD=your_database_password
   ```

3. **Database Setup**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Run the Server**:
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Listings

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/listings/` | List all listings |
| POST | `/api/listings/` | Create a new listing |
| GET | `/api/listings/{id}/` | Retrieve a specific listing |
| PUT | `/api/listings/{id}/` | Update a specific listing |
| DELETE | `/api/listings/{id}/` | Delete a specific listing |

### Bookings

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/bookings/` | List all bookings |
| POST | `/api/bookings/` | Create a new booking |
| GET | `/api/bookings/{id}/` | Retrieve a specific booking |
| PUT | `/api/bookings/{id}/` | Update a specific booking |
| DELETE | `/api/bookings/{id}/` | Delete a specific booking |

## Data Models

### Listing
- `id`: Primary key
- `title`: String (max 200 characters)
- `description`: Text field
- `price`: Decimal field (max 10 digits, 2 decimal places)
- `available`: Boolean field (default: True)

### Booking
- `id`: Primary key
- `listing`: Foreign key to Listing
- `user`: String field (max 100 characters)
- `start_date`: Date field
- `end_date`: Date field

## API Documentation

- **Swagger UI**: `/swagger/`
- **ReDoc**: `/redoc/`
- **JSON Schema**: `/swagger.json`

## Testing with Postman

### Create a Listing
```
POST /api/listings/
Content-Type: application/json

{
    "title": "Beautiful Beach House",
    "description": "Stunning ocean view with private beach access",
    "price": "150.00",
    "available": true
}
```

### Create a Booking
```
POST /api/bookings/
Content-Type: application/json

{
    "listing": 1,
    "user": "john_doe",
    "start_date": "2024-01-15",
    "end_date": "2024-01-20"
}
```

### Get All Listings
```
GET /api/listings/
```

### Get Specific Listing
```
GET /api/listings/1/
```

### Update a Listing
```
PUT /api/listings/1/
Content-Type: application/json

{
    "title": "Updated Beach House",
    "description": "Updated description",
    "price": "200.00",
    "available": false
}
```

### Delete a Listing
```
DELETE /api/listings/1/
```

## Project Structure

```
alx_travel_app/
├── alx_travel_app/
│   ├── settings.py
│   ├── urls.py
│   └── requirement.txt
├── listings/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
└── manage.py
```

## Technologies Used

- Django 5.1.7
- Django REST Framework 3.16.0
- drf-yasg (Swagger documentation)
- MySQL database
- Python 3.x