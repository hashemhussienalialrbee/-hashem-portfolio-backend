"""
Run once to populate the database with Hashem Al-Rabiee's real portfolio content
and create the admin account.

Usage:
    python -m app.seed
"""
import os
from .database import SessionLocal, engine, Base
from . import models, auth

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "hashem")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "changeme123")


def run():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # ---- Admin account (env vars are the single source of truth) ----
    # Remove any admin that doesn't match ADMIN_USERNAME (e.g. old default accounts)
    db.query(models.AdminUser).filter(models.AdminUser.username != ADMIN_USERNAME).delete(synchronize_session=False)
    admin = db.query(models.AdminUser).filter_by(username=ADMIN_USERNAME).first()
    if admin is None:
        db.add(models.AdminUser(
            username=ADMIN_USERNAME,
            hashed_password=auth.get_password_hash(ADMIN_PASSWORD),
        ))
    elif not auth.verify_password(ADMIN_PASSWORD, admin.hashed_password):
        # Password changed in env -> rotate the stored hash
        admin.hashed_password = auth.get_password_hash(ADMIN_PASSWORD)

    # ---- Profile ----
    if not db.query(models.Profile).first():
        db.add(models.Profile(
            name="Hashem Al-Rabiee",
            title="Data Analyst",
            tagline="Data Analyst specializing in Business Intelligence & Power BI. "
                     "I turn complex datasets into clear KPIs and dashboards that drive smarter business decisions.",
            about="Data Analyst specialized in Business Intelligence, turning data into actionable insights that "
                  "drive business performance and decision-making. Experienced in Power BI and SQL with a strong "
                  "focus on KPI analysis and performance optimization.\n\n"
                  "High-Performing Graduate of Correlation One's Advanced Data Analytics program (USAID), with "
                  "250+ hours of hands-on training. Certified by IBM, Microsoft Azure, and DataCamp — based in "
                  "Amman, Jordan.",
            badge_text="Favikon Top 200 Creators — BI & Data Viz · Arabic · LinkedIn · #4 in BI & Data Viz Jordan · #61 Globally",
            stat_projects="8+ BI Projects",
            stat_hours="250h Analytics Training",
            stat_data="$37M+ Data Analyzed",
            skills_tags="Power BI,DAX,SQL,Excel,Python,Data Modeling,KPI Analysis,EDA,Data Cleaning,"
                        "Data Visualization,Business Analysis,AI Fundamentals",
        ))

    # ---- Contact ----
    if not db.query(models.ContactInfo).first():
        db.add(models.ContactInfo(
            headline="Let's Turn Your Data Into Decisions",
            subtext="Open to BI analyst roles, freelance dashboards, and data projects. "
                    "Based in Amman, Jordan — available remotely.",
            email="hashemhussienalialrbee@gmail.com",
            phone="+962 777 235 693",
            linkedin="https://www.linkedin.com/in/hashemalrabiee",
            cv_link="https://drive.google.com/file/d/1fNyJXhRG-2bPVU67Lk6s4yXGcf3LdR8F/view",
            location="Amman, Jordan",
        ))

    # ---- Projects ----
    if db.query(models.Project).count() == 0:
        projects = [
            dict(icon="💰", category="Financial Analytics", title="Finance Performance Dashboard",
                 description="Analyzed $26.8M revenue across departments, identified key drivers, and enabled "
                              "KPI tracking including $13.07M net profit at 48.7% margin.",
                 tools="Power BI,DAX,Data Modeling", metrics="Revenue:$26.8M,Net Profit:$13.07M,Margin:48.7%",
                 github_url="", order=1),
            dict(icon="🏆", category="Sales Analytics", title="Sales & Employee Performance",
                 description="Analyzed $10.48M in sales across 30K+ transactions. Identified top performer at "
                              "$260K and improved data-driven performance tracking.",
                 tools="Power BI,DAX,SQL",
                 github_url="https://github.com/hashemhussienalialrbee/Sales-Employee", order=2),
            dict(icon="🎯", category="Customer Analytics", title="Customer Segmentation Dashboard",
                 description="Analyzed 2,000 customers and $755K revenue to identify high-value segments and "
                              "support targeted marketing strategies.",
                 tools="Power BI,Segmentation,EDA",
                 github_url="https://github.com/hashemhussienalialrbee/Customer-Segmentation", order=3),
            dict(icon="👥", category="HR Analytics", title="HR Analytics Dashboard",
                 description="Built an HR analytics dashboard tracking workforce KPIs, headcount trends, and "
                              "employee performance metrics to support data-driven HR decisions.",
                 tools="Power BI,DAX,KPI Analysis",
                 github_url="https://github.com/hashemhussienalialrbee/HR-Analytics", order=4),
            dict(icon="🏠", category="Real Estate Analytics", title="Al-Raha Housing Company Dashboard",
                 description="Developed a comprehensive business dashboard for Al-Raha Housing Company to track "
                              "sales, units, and financial performance across properties.",
                 tools="Power BI,Data Modeling,DAX",
                 github_url="https://github.com/hashemhussienalialrbee/Housing-Al-Raha-Dashboard-Company", order=5),
            dict(icon="👟", category="Market Analytics", title="Nike Jordan Data Analysis",
                 description="Performed exploratory data analysis on Nike Jordan product data to uncover sales "
                              "trends, top SKUs, and regional performance insights.",
                 tools="Python,EDA,Data Visualization",
                 github_url="https://github.com/hashemhussienalialrbee/Nike-Jordan-Data-Analysis", order=6),
            dict(icon="🚇", category="Urban Analytics", title="Urban Mobility Insights",
                 description="Analyzed urban transportation data to extract mobility patterns, peak usage times, "
                              "and route efficiency insights for city planning support.",
                 tools="Python,Data Analysis,Visualization",
                 github_url="https://github.com/hashemhussienalialrbee/Urban-Mobility-Insights", order=7),
            dict(icon="🤖", category="AI & Personalization", title="Taste-Lens — AI Recommendation System",
                 description="Analyzed user behavior and generated insights for personalized recommendations. "
                              "Enhanced user experience through data-driven personalization.",
                 tools="Python,AI,Behavioral Analytics", order=8),
            dict(icon="🤖", category="AI Automation", title="AI Data Analysis Telegram Bot",
                 description="Built an AI-powered Telegram bot using n8n that connects Google Gemini with Google "
                              "Sheets. Users can query their data in natural language and receive instant "
                              "analysis, KPI summaries, and business recommendations.",
                 tools="n8n,Google Gemini,Telegram API,Google Sheets,AI Agent", order=9),
        ]
        for p in projects:
            db.add(models.Project(**p))

    # ---- Tools ----
    if db.query(models.Tool).count() == 0:
        tools = [
            ("📊", "Power BI", "Dashboards & DAX"), ("🗃️", "SQL", "Data Querying"),
            ("📋", "Excel", "Analysis & Reporting"), ("🐍", "Python", "EDA & Analytics"),
            ("🔢", "DAX", "Data Modeling"), ("☁️", "Azure AI", "AI Fundamentals (AI-900)"),
            ("🧹", "Data Cleaning", "EDA & Prep"), ("📈", "KPI Analysis", "Performance Tracking"),
            ("⚡", "n8n", "Workflow Automation"),
        ]
        for i, (icon, name, desc) in enumerate(tools):
            db.add(models.Tool(icon=icon, name=name, description=desc, order=i))

    # ---- Education ----
    if db.query(models.Education).count() == 0:
        edu = [
            dict(icon="🎓", degree="Bachelor's Degree", field="Business Information Technology",
                 institution="Yarmouk University · Jordan", period="2021 – 2026", order=1),
            dict(icon="🏅", degree="Advanced Data Analytics Trainee", field="",
                 institution="Correlation One — USAID Program", period="Oct 2024 – Mar 2025",
                 description="250+ hours · Recognized as High-Performing Graduate", order=2),
            dict(icon="🌐", degree="Global Virtual Exchange (GVE)", field="International Program",
                 institution="Shenandoah University · USA", period="", order=3),
        ]
        for e in edu:
            db.add(models.Education(**e))

    # ---- Certifications ----
    if db.query(models.Certification).count() == 0:
        certs = [
            ("📊 Data & BI", "Tech for Jobs — Advanced Data Analytics", "USAID / Correlation One", ""),
            ("📊 Data & BI", "Data Analyst in Power BI", "DataCamp", ""),
            ("📊 Data & BI", "Power BI Intensive", "Qafza Tech", ""),
            ("📊 Data & BI", "Data Analytics & Business Intelligence", "HTU", ""),
            ("🤖 Tech & AI", "IBM Data Analyst Professional Certificate", "IBM", ""),
            ("🤖 Tech & AI", "Microsoft Azure AI Fundamentals (AI-900)", "Microsoft", ""),
            ("🤖 Tech & AI", "Fundamentals of Accelerated Computing with CUDA C/C++", "NVIDIA", "Dec 2024"),
            ("🤖 Tech & AI", "Accelerating CUDA C++ Applications with Multiple GPUs", "NVIDIA", "Dec 2024"),
            ("💼 Business & Leadership", "Business Analysis", "HTU", ""),
            ("💼 Business & Leadership", "Leadership", "HTU", ""),
            ("💼 Business & Leadership", "Management", "HTU", ""),
        ]
        for i, (cat, title, issuer, date) in enumerate(certs):
            db.add(models.Certification(category=cat, title=title, issuer=issuer, date=date, order=i))

    # ---- Experience ----
    if db.query(models.Experience).count() == 0:
        exp = [
            dict(period="2024 – Present", title="Data Analyst", organization="Practical Projects & Case Studies",
                 bullets="Built Power BI dashboards to track KPIs and performance.\n"
                         "Analyzed datasets to identify trends and performance gaps.\n"
                         "Transformed raw data into actionable insights for business decisions.", order=1),
            dict(period="Oct 2024 – Mar 2025", title="Advanced Data Analytics Trainee",
                 organization="Correlation One — USAID Program",
                 bullets="Completed 250+ hours of training in data analytics.\n"
                         "Performed data cleaning, EDA, and visualization using Python and Power BI.\n"
                         "Recognized as High-Performing Graduate.", order=2),
            dict(period="Mar 2024 – Mar 2025", title="HTUX Ambassador",
                 organization="Al Hussein Technical University (HTU) · Yarmouk University",
                 bullets="Represented HTU and HTUX platform at Yarmouk University campus.\n"
                         "Promoted digital skills, UX design, and tech career opportunities to students.\n"
                         "Participated in events including MedRoots Summit and HTU Career Day as an official "
                         "ambassador.", order=3),
        ]
        for e in exp:
            db.add(models.Experience(**e))

    # ---- Languages ----
    if db.query(models.Language).count() == 0:
        db.add(models.Language(flag="🇯🇴", name="Arabic", level="Native", order=1))
        db.add(models.Language(flag="🇬🇧", name="English", level="Professional", order=2))

    # ---- Workshops ----
    if db.query(models.Workshop).count() == 0:
        workshops = [
            ("🗄️", "SQL Intensive Course", "Qafza Tech", "Jan 2026"),
            ("🤖", "AI Tools for Marketers Workshop", "Qafza Tech", "Dec 2025"),
            ("🐙", "Git and GitHub — Practical Workshop", "App Trainers", "Nov 2025"),
            ("📊", "KPI & Institutional Performance Fundamentals", "Voxoura", "May 2025"),
            ("🎨", "Design Thinking for Career Growth", "Voxoura", "May 2025"),
            ("💼", "Mastering Job Interviews — Success Strategies", "Voxoura", "Apr 2025"),
            ("🗃️", "Intensive SQL Database Course", "Qafza Tech · Masna3", "Feb 2025"),
            ("⚙️", "Data Engineering Intensive Course", "Qafza Tech", "Feb 2025"),
            ("📈", "Power BI Workshop", "IEEE Computer Society", "Jan 2025"),
            ("📋", "Project Management Foundation", "EDRAAK", "Oct 2024"),
        ]
        for i, (icon, title, provider, date) in enumerate(workshops):
            db.add(models.Workshop(icon=icon, title=title, provider=provider, date=date, order=i))

    # ---- Events ----
    if db.query(models.Event).count() == 0:
        events = [
            ("🛡️", "C8 2025 — Cybersecurity Conference", "SOFEX Jordan · NCSCJO · Under Crown Prince Patronage",
             "2025", "https://www.linkedin.com/posts/hashemalrabiee_aepaesaelaetaeuabraepaesaebaeyaeqaezaepaeuaey-activity-7397591189039972352-WpA4"),
            ("🔐", "CyberAI 2025 — Job Fair", "Green Circle · Jordan Engineers Association", "2025",
             "https://www.linkedin.com/posts/hashemalrabiee_cyberai2025-greencircle-cybersecurity-activity-7384913983998152704-ljaR"),
            ("💡", "SDK Graphicode Expo 2025", "SDK Training Center", "2025",
             "https://www.linkedin.com/posts/hashemalrabiee_sdk-graphicodeabrexpo-innovation-activity-7377316104643190785-XAGQ"),
            ("🌱", "MedRoots Summit 2025", "HTU · HTUX — University Ambassador", "2025",
             "https://www.linkedin.com/posts/hashemalrabiee_htu-htux-medroots-activity-7372709851031846912-Adw5"),
            ("🤖", "Sci-Con — AI & Networking", "Faraday Educational Group · Amman", "Aug 2025",
             "https://www.linkedin.com/posts/hashemalrabiee_scicon-ai-networking-activity-7365290297884303360-j6MU"),
            ("💼", "HTU Career Day 2025", "Al Hussein Technical University · HTUX", "2025",
             "https://www.linkedin.com/posts/hashemalrabiee_htu-careerday-htux-activity-7356663233547575296-p-Sj"),
            ("🎮", "12th Electronic Games Industry Summit", "Yarmouk University", "2024",
             "https://www.linkedin.com/posts/hashemalrabiee_gamingindustry-technology-education-activity-7261113111670140929-r9QO"),
            ("🚀", "JOPACC Fintech Rally Hackathon", "JoPACC · Yarmouk University", "2024",
             "https://www.linkedin.com/posts/hashemalrabiee_jopacc-hackathon-fintechrally-activity-7220899887410724864-fnNQ"),
        ]
        for i, (icon, title, organizer, date, link) in enumerate(events):
            db.add(models.Event(icon=icon, title=title, organizer=organizer, date=date, link=link, order=i))

    # ---- Skills ----
    if db.query(models.Skill).count() == 0:
        skills = [
            ("📊 Business Intelligence", "Power BI", 95), ("📊 Business Intelligence", "DAX & Data Modeling", 90),
            ("📊 Business Intelligence", "KPI Analysis", 93), ("📊 Business Intelligence", "Data Visualization", 88),
            ("🗃️ Data & Analytics", "SQL", 90), ("🗃️ Data & Analytics", "Excel & Power Query", 92),
            ("🗃️ Data & Analytics", "Data Cleaning & EDA", 88), ("🗃️ Data & Analytics", "Python (Pandas)", 72),
            ("💼 Business & Strategy", "Business Analysis", 85), ("💼 Business & Strategy", "Performance Reporting", 90),
            ("💼 Business & Strategy", "Data-Driven Strategy", 83),
            ("🤖 Tech & AI", "Azure AI Fundamentals", 78), ("🤖 Tech & AI", "Machine Learning Basics", 65),
            ("🤖 Tech & AI", "AI-Based Analytics", 70), ("🤖 Tech & AI", "n8n Workflow Automation", 75),
        ]
        for i, (cat, name, pct) in enumerate(skills):
            db.add(models.Skill(category=cat, name=name, percentage=pct, order=i))

    # ---- Testimonials ----
    if db.query(models.Testimonial).count() == 0:
        testimonials = [
            ("TA", "Tarek Atwan", "AI & Data Science Instructor · Correlation One",
             "Hashem's dedication to completing an intensive 250-hour training through Correlation One's Tech "
             "for Jobs program demonstrates not only his technical skills but also his dedication, hard work, "
             "time management, and passion for the field. With weekly assignments and required projects, "
             "Hashem graduated as a High-Performing Graduate."),
            ("EA", "Esraa Al Ahmad", "Higher Education & Digital Transformation Specialist · Mentor",
             "Hashem demonstrated exceptional commitment, curiosity, and willingness to learn. He actively "
             "participated, asked meaningful questions, and applied concepts with confidence and clarity."),
            ("AZ", "Ali Zahrawi", "Assistant Professor in Information Technology · Teacher",
             "It is my pleasure to recommend Hashem who demonstrated strong skills in web development and "
             "project management, showing creativity, responsibility, and eagerness to learn."),
            ("TN", "Tasnim Ali", "AI Consultant · Qafza Tech · Teacher",
             "Hashem recently completed a series of workshops with Qafza Company and demonstrated exceptional "
             "dedication, enthusiasm, and a keen ability to grasp complex concepts quickly."),
            ("BA", "Belal Abuata", "Associate Professor · Yarmouk University · Teacher",
             "Hashem is a very smart and hardworking student. He likes challenges and team work."),
            ("OJ", "Osama Jaber", "PMP® Instructor · IT Consultant · Mentor",
             "Hashem is a dedicated worker, hard working and has team spirit, and fun to work with."),
            ("AR", "Dr. Ahmad Rawashdeh", "Assistant Professor of Computer Science · Yarmouk University",
             "Hashem is a proactive student who likes to take opportunity and make the best out of them. He has "
             "taken several certificates about AI, data science, and business."),
        ]
        for i, (initials, name, role, text) in enumerate(testimonials):
            db.add(models.Testimonial(initials=initials, name=name, role=role, text=text, rating=5, order=i))

    db.commit()
    db.close()
    print("✅ Seed complete. Admin account synced from environment variables.")


if __name__ == "__main__":
    run()
