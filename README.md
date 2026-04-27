Hospital Management API

A production-ready backend for managing Doctors, Patients, and Appointments using FastAPI and SQLAlchemy.

🚀 Features
👨‍⚕️ Doctor management (create, list, get by ID)
🧑 Patient management
📅 Appointment scheduling
🔐 Authentication (JWT)
📊 Pagination support
🗄️ MySQL database integration
⚡ FastAPI auto-generated docs
🛠️ Tech Stack
FastAPI
SQLAlchemy
MySQL
Uvicorn
Pydantic
📁 Project Structure
app/
 ├── main.py
 ├── core/
 │    └── config.py
 ├── db/
 │    └── database.py
 ├── models/
 │    └── models.py
 ├── schemas/
 │    └── schemas.py
 ├── crud/
 │    ├── doctor.py
 │    ├── patient.py
 │    └── appointment.py
 ├── routers/
 │    ├── doctor.py
 │    ├── patient.py
 │    ├── Appointment.py
 │    └── auth.py
 └── utils/
      └── pagination.py
.env
⚙️ Setup Instructions
1️⃣ Clone the repository
git clone <your-repo-url>
cd <your-project-folder>
2️⃣ Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install dependencies
pip install fastapi uvicorn sqlalchemy pymysql python-dotenv
4️⃣ Configure environment variables

Create a .env file in root:

DATABASE_URL=mysql+pymysql://root:password@localhost/hospital_db
SECRET_KEY=your_generated_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
5️⃣ Run the server
uvicorn app.main:app --reload
📚 API Documentation

Once running, open:

Swagger UI:
http://127.0.0.1:8000/docs
ReDoc:
http://127.0.0.1:8000/redoc
📌 API Endpoints
👨‍⚕️ Doctors
POST /doctors/ → Create doctor
GET /doctors/ → Get all doctors (with pagination)
GET /doctors/{id} → Get doctor by ID
🧑 Patients
POST /patients/ → Create patient
GET /patients/ → Get all patients
📅 Appointments
POST /appointments/ → Create appointment
GET /appointments/ → List appointments
GET /appointments/patient/{id} → Get by patient
GET /appointments/doctor/{id} → Get by doctor
🔐 Auth
POST /auth/login → Login & get JWT token
📊 Pagination Example
GET /doctors?page=1&size=10
⚠️ Notes
Ensure MySQL is running

Tables are auto-created using:

Base.metadata.create_all(bind=engine)
Use strong SECRET_KEY for security
🧠 Future Improvements
✅ Role-based access (Admin/Doctor/Patient)
✅ Appointment conflict prevention
✅ Search & filtering
✅ Docker support
✅ Alembic migrations
👨‍💻 Author

Ramya

📜 License

This project is for learning and development purposes.
