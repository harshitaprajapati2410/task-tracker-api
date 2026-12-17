from pydantic import BaseModel, Field


class LeaveRequest(BaseModel):
    request_id: int
    employee_name: str
    leave_type: str
    days: int = Field(gt=0)
    status: str = "pending"


class LeaveStatus(BaseModel):
    status: str
