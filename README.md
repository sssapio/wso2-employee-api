
# Employee Management API

A containerised REST API for managing employee records, exposed through WSO2 API Manager as an API gateway.

## Project Overview

This project demonstrates how to build a REST API, containerise it with Docker, orchestrate services with Docker Compose, and expose the backend through WSO2 API Manager.

The API supports retrieving all employees and retrieving an individual employee by ID.

## Architecture

The project uses the following architecture:

Client (Postman)
       |
       v
WSO2 API Manager
       |
       v
Employee Management API (FastAPI)
       |
       v
Employee Data

Docker Compose manages the backend API and WSO2 API Manager containers.

## Technologies Used

- Python
- FastAPI
- Docker
- Docker Compose
- WSO2 API Manager 4.4.0
- Postman

## API Endpoints

The backend exposes the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | /employees | Retrieve all employees |
| GET | /employees/{employee_id} | Retrieve an employee by ID |

### Example Responses

Successful request:

GET /employees/1

    {
        "id": 1,
        "name": "John Doe",
        "email": "john@example.com",
        "department": "Engineering"
    }

Employee not found:

GET /employees/99

    {
        "detail": "Employee not found"
    }

## Running the Project

### Prerequisites

- Docker Desktop
- Docker Compose

### Start the services

From the project root, run:

    docker compose up --build -d

### Check running containers

    docker compose ps

### Stop the services

    docker compose down

## Accessing the Services

Backend API:

    http://localhost:8000

FastAPI Swagger Documentation:

    http://localhost:8000/docs

WSO2 Publisher Portal:

    https://localhost:9443/publisher

WSO2 Developer Portal:

    https://localhost:9443/devportal

## WSO2 API Gateway

The backend is exposed through WSO2 API Manager.

API Name: EmployeeManagementAPI

API Version: 1.0.0

API Context: /employees

Backend service URL (inside Docker network):

    http://employee-api:8000

Gateway base URL:

    https://localhost:8243/employees/1.0.0

### WSO2 Configuration Notes

Docker Compose starts the FastAPI backend and WSO2 API Manager containers.

The EmployeeManagementAPI was configured manually through the WSO2 Publisher Portal. To reproduce the gateway setup on a fresh environment:

1. Start the services using Docker Compose.
2. Open the WSO2 Publisher Portal.
3. Create an API named EmployeeManagementAPI.
4. Configure the backend URL as http://employee-api:8000.
5. Configure the GET resources for /employees and /employees/{employee_id}.
6. Deploy and publish the API.
7. Subscribe to the API through the Developer Portal.
8. Generate an OAuth2 access token and use it as a Bearer token when testing the gateway.

Note: The API configuration and subscription are not automatically provisioned by Docker Compose.
### Gateway Endpoints

| Method | Gateway Endpoint |
|---|---|
| GET | /employees/1.0.0/employees |
| GET | /employees/1.0.0/employees/1 |

Requests through the gateway require a valid OAuth2 Bearer access token generated through the WSO2 Developer Portal.

## Testing

The following tests were performed through the WSO2 API Gateway:

- Retrieve all employees: 200 OK
- Retrieve employee by ID: 200 OK
- Retrieve a non-existent employee: 404 Not Found
- Invalid or missing authentication credentials: 401 Unauthorized response from WSO2

## Notes

The employee records are stored in an in-memory Python list. They reset when the backend container restarts.

This project was developed as a practical demonstration of REST API development, API management, authentication, and container orchestration.
