from schemas import Resume

resume_data = {
    "name": "John Doe",
    # "email": "john@gmail.com",
    # "skills": ["Python", "FastAPI", "React"],
    "work_experience": [
        {
            "company": "ABC Technologies",
            "role": "Software Engineer",
            "start_date": "2022-01",
            "end_date": "2024-12"
        }
    ],
    "education": [
        {
            "degree": "B.Tech",
            "institution": "XYZ University",
            "graduation_year": 2021
        }
    ],
    "total_years_experience": 0
}

resume = Resume.model_validate(resume_data)

print(resume)
print(type(resume))
print(type(resume.work_experience[0]))