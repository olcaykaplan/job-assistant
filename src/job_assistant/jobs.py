from typing import TypedDict


class Job(TypedDict):
    title: str
    company: str
    location: str
    skills: list[str]
    visa: bool


jobs: list[Job] = [
    {
        "title": "Frontend Developer",
        "company": "Google",
        "location": "Remote",
        "skills": ["React", "JavaScript", "CSS"],
        "visa": True
    },
    {
        "title": "Backend Developer",
        "company": "Spotify",
        "location": "Berlin, Germany",
        "skills": ["Node.js", "NestJS", "TypeScript"],
        "visa": False
    },
    {
        "title": "Full Stack Developer",
        "company": "Trivago",
        "location": "Düsseldorf, Germany",
        "skills": ["React", "Node.js", "Python"],
        "visa": True
    },
]


# buryaa nasıl bir type gelmlli typescriptdeki gibi job type çıkaraibliyor muyum
def find_job(company: str) -> Job:
    for job in jobs:
        if job["company"] == company:
            return job  # append yapıp tüm aynı compay işlerini döndürebilirdim
    raise ValueError(f"{company} için iş bulunamadı.")
