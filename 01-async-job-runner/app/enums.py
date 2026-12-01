from enum import Enum


class JobStatus(Enum):
    PENDING = 'PENDING'
    RUNNING = 'RUNNING'
    COMPLETED = 'COMPLETED'
    FAILED = 'FAILED'
    CANCELLED = 'CANCELLED'

class JobType(Enum):
    SLEEP = 'sleep'
    HTTP_REQUEST = 'http_request'
    URL_CHECK = 'url_check'
    BATCH_HTTP = 'batch_http'