# apps/tenants/visitor/application/use_cases.py
class RegisterVisitor:
    def __init__(self, visitor_repo):
        self.visitor_repo = visitor_repo

    def execute(self, name, purpose, check_in):
        visitor = self.visitor_repo.create(name, purpose, check_in)
        return visitor

class CheckoutVisitor:
    def __init__(self, visitor_repo):
        self.visitor_repo = visitor_repo

    def execute(self, visitor_id, check_out):
        return self.visitor_repo.checkout(visitor_id, check_out)
