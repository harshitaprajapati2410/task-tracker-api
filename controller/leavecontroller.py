
from fastapi import Response
from model.leaveModel import LeaveRequest

leaves = []


def get_leaves_all_controller(response: Response, leave_type: str = None):
    try:
        if leave_type:
            result = []
            for leave in leaves:
                if leave.leave_type == leave_type:
                    result.append(leave)

            response.status_code = 200
            return {"message": "Leave get Successfully", "Leaves": result}

        response.status_code = 200
        return {"message": "Leave get Successfully", "Leaves": leaves}

    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": str(e), "isSuccess": False}


def create_leave_controller(leave: LeaveRequest, response: Response):
    try:
        leaves.append(leave)
        response.status_code = 201
        return {
            "message": "Leave created Successfully",
            "leave": leave
        }

    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": str(e), "isSuccess": False}


def get_leave_controller(request_id: int, response: Response):
    try:
        for leave in leaves:
            if leave.request_id == request_id:
                response.status_code = 200
                return {"message": leave, "isSuccess": True}

        response.status_code = 404
        return {"message": "Leave Not found", "isSuccess": False}

    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": "Error Fetching Leave", "isSuccess": False}


def update_leave_status_controller(request_id: int, status: str, response: Response):
    try:
        for leave in leaves:
            if leave.request_id == request_id:

                if status not in ["approved", "rejected"]:
                    response.status_code = 400
                    return {"message": "Invalid status", "isSuccess": False}

                leave.status = status
                response.status_code = 200

                return {
                    "message": "Leave status updated Successfully",
                    "isSuccess": True
                }

        response.status_code = 404
        return {"message": "Leave Not found", "isSuccess": False}

    except Exception as e:
        print(e)
        response.status_code = 500
        return {"message": "Error Updating Leave", "isSuccess": False}
