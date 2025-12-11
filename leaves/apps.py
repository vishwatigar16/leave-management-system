from django.apps import AppConfig

class LeavesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'leaves'

    def ready(self):
        # Auto-create default data and sample records
        from django.contrib.auth.models import User
        from django.db.utils import OperationalError, ProgrammingError
        from accounts.models import Profile
        from .models import LeaveType, Leave

        try:
            # 1) Default leave types
            default_types = [
                ("CL", "Casual Leave"),
                ("SL", "Sick Leave"),
                ("EL", "Earned Leave"),
            ]
            for code, name in default_types:
                LeaveType.objects.get_or_create(code=code, name=name)

            # 2) Sample users (employee + manager)
            emp, created_emp = User.objects.get_or_create(
                username="employee1",
                defaults={"email": "emp1@example.com"}
            )
            if created_emp:
                emp.set_password("emp12345")
                emp.save()
                Profile.objects.create(user=emp, role="EMPLOYEE")

            mgr, created_mgr = User.objects.get_or_create(
                username="manager1",
                defaults={"email": "mgr1@example.com"}
            )
            if created_mgr:
                mgr.set_password("manager123")
                mgr.save()
                Profile.objects.create(user=mgr, role="MANAGER")

            # 3) Sample leaves for employee1 (only if none exist)
            if Leave.objects.filter(user=emp).count() == 0:
                cl = LeaveType.objects.get(code="CL")
                sl = LeaveType.objects.get(code="SL")
                el = LeaveType.objects.get(code="EL")

                Leave.objects.create(
                    user=emp,
                    leave_type=cl,
                    start_date="2025-01-10",
                    end_date="2025-01-12",
                    reason="Personal work",
                    status="PENDING",
                )

                Leave.objects.create(
                    user=emp,
                    leave_type=sl,
                    start_date="2025-01-03",
                    end_date="2025-01-04",
                    reason="Fever and rest",
                    status="APPROVED",
                    manager_comment="Get well soon",
                )

                Leave.objects.create(
                    user=emp,
                    leave_type=el,
                    start_date="2025-02-01",
                    end_date="2025-02-05",
                    reason="Vacation trip",
                    status="REJECTED",
                    manager_comment="Project deadline during this period",
                )

        except (OperationalError, ProgrammingError):
            # Database not ready (e.g., during first migrate)
            pass
