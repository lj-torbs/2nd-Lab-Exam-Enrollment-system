from enrollment import Enrollment

enrollment = Enrollment()

enrollment.enroll_student("2026-001", "Programming 1")
enrollment.enroll_student("2026-001", "Database Systems")

enrollment.view_enrollments("2026-001")