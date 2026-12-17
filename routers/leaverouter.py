
from fastapi import APIRouter, Response
from controller.leavecontroller import (
    create_leave_controller,
    get_leaves_all_controller,
    get_leave_controller,
    update_leave_status_controller
)
from model.leaveModel import LeaveRequest, LeaveStatus

lrouter = APIRouter(
    prefix="/leaves",
    tags=["leaves"]
)


@lrouter.post('/')
def create_leave(leave: LeaveRequest, response: Response):
    return create_leave_controller(leave, response)


@lrouter.get('/')
def get_leaves(response: Response, leave_type: str = None):
    return get_leaves_all_controller(response, leave_type)


@lrouter.get('/{request_id}')
def get_leave(request_id: int, response: Response):
    return get_leave_controller(request_id, response)


@lrouter.patch('/{request_id}/status')
def update_leave_status(request_id: int, leave: LeaveStatus, response: Response):
    return update_leave_status_controller(request_id, leave.status, response)
