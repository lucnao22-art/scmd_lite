# apps/tenants/patrol/application/use_cases.py
class ConfirmPatrolPoint:
    def __init__(self, patrol_repo):
        self.patrol_repo = patrol_repo

    def execute(self, patrol_point, timestamp, guard_id):
        if not patrol_point.is_valid_time(timestamp):
            raise ValueError("Thời gian tuần tra không hợp lệ")
        return self.patrol_repo.save(patrol_point, guard_id, timestamp)
