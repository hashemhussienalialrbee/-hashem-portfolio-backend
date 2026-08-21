from pydantic import BaseModel, ConfigDict
from typing import Optional


class ORMBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ---- Auth ----
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    username: str
    password: str


# ---- Project ----
class ProjectBase(BaseModel):
    icon: str = "📊"
    category: str = ""
    title: str
    description: str = ""
    tools: str = ""
    metrics: str = ""
    github_url: str = ""
    image_url: str = ""
    order: int = 0


class ProjectCreate(ProjectBase):
    pass


class ProjectRead(ProjectBase, ORMBase):
    id: int


# ---- Tool ----
class ToolBase(BaseModel):
    icon: str = "🛠️"
    name: str
    description: str = ""
    order: int = 0


class ToolCreate(ToolBase):
    pass


class ToolRead(ToolBase, ORMBase):
    id: int


# ---- Education ----
class EducationBase(BaseModel):
    icon: str = "🎓"
    degree: str
    field: str = ""
    institution: str = ""
    period: str = ""
    description: str = ""
    order: int = 0


class EducationCreate(EducationBase):
    pass


class EducationRead(EducationBase, ORMBase):
    id: int


# ---- Certification ----
class CertificationBase(BaseModel):
    category: str = ""
    title: str
    issuer: str = ""
    date: str = ""
    image_url: str = ""
    order: int = 0


class CertificationCreate(CertificationBase):
    pass


class CertificationRead(CertificationBase, ORMBase):
    id: int


# ---- Experience ----
class ExperienceBase(BaseModel):
    period: str = ""
    title: str
    organization: str = ""
    bullets: str = ""
    order: int = 0


class ExperienceCreate(ExperienceBase):
    pass


class ExperienceRead(ExperienceBase, ORMBase):
    id: int


# ---- Language ----
class LanguageBase(BaseModel):
    flag: str = "🌐"
    name: str
    level: str = ""
    order: int = 0


class LanguageCreate(LanguageBase):
    pass


class LanguageRead(LanguageBase, ORMBase):
    id: int


# ---- Workshop ----
class WorkshopBase(BaseModel):
    icon: str = "📋"
    title: str
    provider: str = ""
    date: str = ""
    order: int = 0


class WorkshopCreate(WorkshopBase):
    pass


class WorkshopRead(WorkshopBase, ORMBase):
    id: int


# ---- Event ----
class EventBase(BaseModel):
    icon: str = "💡"
    title: str
    organizer: str = ""
    date: str = ""
    link: str = ""
    image_url: str = ""
    order: int = 0


class EventCreate(EventBase):
    pass


class EventRead(EventBase, ORMBase):
    id: int


# ---- Skill ----
class SkillBase(BaseModel):
    category: str = ""
    name: str
    percentage: int = 80
    order: int = 0


class SkillCreate(SkillBase):
    pass


class SkillRead(SkillBase, ORMBase):
    id: int


# ---- Testimonial ----
class TestimonialBase(BaseModel):
    initials: str = ""
    name: str
    role: str = ""
    text: str
    rating: int = 5
    order: int = 0


class TestimonialCreate(TestimonialBase):
    pass


class TestimonialRead(TestimonialBase, ORMBase):
    id: int


# ---- ContactInfo (singleton) ----
class ContactInfoBase(BaseModel):
    headline: str = ""
    subtext: str = ""
    email: str = ""
    phone: str = ""
    linkedin: str = ""
    cv_link: str = ""
    location: str = ""


class ContactInfoUpdate(ContactInfoBase):
    pass


class ContactInfoRead(ContactInfoBase, ORMBase):
    id: int


# ---- Profile (singleton) ----
class ProfileBase(BaseModel):
    name: str = ""
    title: str = ""
    tagline: str = ""
    about: str = ""
    badge_text: str = ""
    stat_projects: str = ""
    stat_hours: str = ""
    stat_data: str = ""
    skills_tags: str = ""
    photo_url: str = ""


class ProfileUpdate(ProfileBase):
    pass


class ProfileRead(ProfileBase, ORMBase):
    id: int
