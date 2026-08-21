import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from . import models
from .database import engine
from .routers import auth as auth_router
from .routers import singletons
from .routers import upload as upload_router
from .routers.generic import make_crud_router
from . import schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hashem Al-Rabiee Portfolio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten to your Netlify domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

app.include_router(auth_router.router)
app.include_router(singletons.router)
app.include_router(upload_router.router)

app.include_router(make_crud_router(
    model=models.Project, create_schema=schemas.ProjectCreate, read_schema=schemas.ProjectRead,
    prefix="/api/projects", tag="projects",
))
app.include_router(make_crud_router(
    model=models.Tool, create_schema=schemas.ToolCreate, read_schema=schemas.ToolRead,
    prefix="/api/tools", tag="tools",
))
app.include_router(make_crud_router(
    model=models.Education, create_schema=schemas.EducationCreate, read_schema=schemas.EducationRead,
    prefix="/api/education", tag="education",
))
app.include_router(make_crud_router(
    model=models.Certification, create_schema=schemas.CertificationCreate, read_schema=schemas.CertificationRead,
    prefix="/api/certifications", tag="certifications",
))
app.include_router(make_crud_router(
    model=models.Experience, create_schema=schemas.ExperienceCreate, read_schema=schemas.ExperienceRead,
    prefix="/api/experience", tag="experience",
))
app.include_router(make_crud_router(
    model=models.Language, create_schema=schemas.LanguageCreate, read_schema=schemas.LanguageRead,
    prefix="/api/languages", tag="languages",
))
app.include_router(make_crud_router(
    model=models.Workshop, create_schema=schemas.WorkshopCreate, read_schema=schemas.WorkshopRead,
    prefix="/api/workshops", tag="workshops",
))
app.include_router(make_crud_router(
    model=models.Event, create_schema=schemas.EventCreate, read_schema=schemas.EventRead,
    prefix="/api/events", tag="events",
))
app.include_router(make_crud_router(
    model=models.Skill, create_schema=schemas.SkillCreate, read_schema=schemas.SkillRead,
    prefix="/api/skills", tag="skills",
))
app.include_router(make_crud_router(
    model=models.Testimonial, create_schema=schemas.TestimonialCreate, read_schema=schemas.TestimonialRead,
    prefix="/api/testimonials", tag="testimonials",
))


@app.get("/")
def root():
    return {"status": "ok", "service": "Hashem Al-Rabiee Portfolio API"}


@app.get("/api/health")
def health():
    return {"status": "healthy"}
