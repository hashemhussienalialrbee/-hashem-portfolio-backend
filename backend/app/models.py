from sqlalchemy import Column, Integer, String, Text, Boolean
from .database import Base


class AdminUser(Base):
    __tablename__ = "admin_users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(80), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)


class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    icon = Column(String(10), default="📊")
    category = Column(String(120), default="")
    title = Column(String(200), nullable=False)
    description = Column(Text, default="")
    tools = Column(String(300), default="")  # comma separated
    metrics = Column(String(300), default="")  # e.g. "Revenue:$26.8M,Margin:48.7%"
    github_url = Column(String(300), default="")
    image_url = Column(String(500), default="")
    order = Column(Integer, default=0)


class Tool(Base):
    __tablename__ = "tools"
    id = Column(Integer, primary_key=True, index=True)
    icon = Column(String(10), default="🛠️")
    name = Column(String(120), nullable=False)
    description = Column(String(200), default="")
    order = Column(Integer, default=0)


class Education(Base):
    __tablename__ = "education"
    id = Column(Integer, primary_key=True, index=True)
    icon = Column(String(10), default="🎓")
    degree = Column(String(200), nullable=False)
    field = Column(String(200), default="")
    institution = Column(String(200), default="")
    period = Column(String(100), default="")
    description = Column(Text, default="")
    order = Column(Integer, default=0)


class Certification(Base):
    __tablename__ = "certifications"
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(120), default="")
    title = Column(String(250), nullable=False)
    issuer = Column(String(200), default="")
    date = Column(String(50), default="")
    image_url = Column(String(500), default="")
    order = Column(Integer, default=0)


class Experience(Base):
    __tablename__ = "experience"
    id = Column(Integer, primary_key=True, index=True)
    period = Column(String(100), default="")
    title = Column(String(200), nullable=False)
    organization = Column(String(200), default="")
    bullets = Column(Text, default="")  # newline separated
    order = Column(Integer, default=0)


class Language(Base):
    __tablename__ = "languages"
    id = Column(Integer, primary_key=True, index=True)
    flag = Column(String(10), default="🌐")
    name = Column(String(80), nullable=False)
    level = Column(String(80), default="")
    order = Column(Integer, default=0)


class Workshop(Base):
    __tablename__ = "workshops"
    id = Column(Integer, primary_key=True, index=True)
    icon = Column(String(10), default="📋")
    title = Column(String(250), nullable=False)
    provider = Column(String(200), default="")
    date = Column(String(50), default="")
    order = Column(Integer, default=0)


class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True, index=True)
    icon = Column(String(10), default="💡")
    title = Column(String(250), nullable=False)
    organizer = Column(String(200), default="")
    date = Column(String(50), default="")
    link = Column(String(400), default="")
    image_url = Column(String(500), default="")
    order = Column(Integer, default=0)


class Skill(Base):
    __tablename__ = "skills"
    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(120), default="")
    name = Column(String(150), nullable=False)
    percentage = Column(Integer, default=80)
    order = Column(Integer, default=0)


class Testimonial(Base):
    __tablename__ = "testimonials"
    id = Column(Integer, primary_key=True, index=True)
    initials = Column(String(5), default="")
    name = Column(String(150), nullable=False)
    role = Column(String(250), default="")
    text = Column(Text, nullable=False)
    rating = Column(Integer, default=5)
    order = Column(Integer, default=0)


class ContactInfo(Base):
    __tablename__ = "contact_info"
    id = Column(Integer, primary_key=True, index=True)
    headline = Column(String(300), default="")
    subtext = Column(Text, default="")
    email = Column(String(150), default="")
    phone = Column(String(50), default="")
    linkedin = Column(String(300), default="")
    cv_link = Column(String(400), default="")
    location = Column(String(150), default="")


class Profile(Base):
    __tablename__ = "profile"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), default="")
    title = Column(String(200), default="")
    tagline = Column(Text, default="")
    about = Column(Text, default="")
    badge_text = Column(String(300), default="")
    stat_projects = Column(String(50), default="")
    stat_hours = Column(String(50), default="")
    stat_data = Column(String(50), default="")
    skills_tags = Column(String(500), default="")  # comma separated pills
    photo_url = Column(String(500), default="")
