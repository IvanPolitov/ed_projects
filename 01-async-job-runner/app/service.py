from app.enums import JobStatus
from app.schemas import Job, JobCreate

current_id = 1
test_arr = []

def create_job(date: JobCreate):
    global current_id
    new_job = Job(job_id=current_id,
                  type=date.type,
                  params=date.params)
    current_id += 1
    test_arr.append(new_job)
    return new_job

def get_job(job_id: int):
    for job in test_arr:
        if job.job_id == job_id:
            return job
    return None

def list_jobs():
    return test_arr

def cancel_job(job_id: int):
    job = get_job(job_id)
    if job:
        job.status = JobStatus.CANCELLED
        return job
    return None