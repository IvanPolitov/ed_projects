from app.enums import JobStatus, JobType
from pydantic import BaseModel


class JobCreate(BaseModel):
    type: JobType
    params: dict

class Job(JobCreate):
    job_id: int
    status: JobStatus = JobStatus.PENDING
    result: dict | None = None
    error: str | None = None
