import math

import bcrypt

from src.database.config import actor, backend, execute


def hash_pass(pwd):
    if not pwd or len(pwd.encode()) > 72:
        raise ValueError("Invalid bcrypt password length")
    return bcrypt.hashpw(pwd.encode(), bcrypt.gensalt()).decode()


def check_pass(pwd, hashed):
    return bool(pwd) and len(pwd.encode()) <= 72 and bcrypt.checkpw(pwd.encode(), hashed.encode())


def check_teacher_exists(username):
    query = backend().table("teachers").select("username").eq("username", username.strip())
    return bool(execute(query, "credentials"))


def create_teacher(username, password, name):
    if not username.strip() or not name.strip():
        raise ValueError("Missing teacher details")
    data = {"username": username.strip(), "password": hash_pass(password), "name": name.strip()}
    query = backend().table("teachers").insert(data).select("teacher_id,username,name")
    return execute(query, "credentials", required=True)


def teacher_login(username, password):
    query = backend().table("teachers").select("teacher_id,username,name,password").eq("username", username.strip())
    rows = execute(query, "credentials")
    if rows and check_pass(password, rows[0]["password"]):
        return {key: rows[0][key] for key in ("teacher_id", "username", "name")}
    return None


def get_all_students():
    # Used only by server-side face recognition. Page past the API row limit.
    students = []
    while True:
        query = backend().table("students").select("student_id,name,face_embedding")
        page = execute(query.order("student_id").range(len(students), len(students) + 999), "recognition")
        if not page:
            return students
        students.extend(page)


def embedding(values):
    if values is None:
        return None
    vector = [float(x) for x in values]
    if not vector or not all(map(math.isfinite, vector)):
        raise ValueError("Invalid biometric vector")
    return vector


def create_student(new_name, face_embedding=None, voice_embedding=None):
    if not new_name.strip():
        raise ValueError("Missing student name")
    data = {"name": new_name.strip(), "face_embedding": embedding(face_embedding),
            "voice_embedding": embedding(voice_embedding)}
    query = backend().table("students").insert(data).select("student_id,name")
    return execute(query, "recognition", required=True)


def create_subject(subject_code, name, section, teacher_id):
    data = {"subject_code": subject_code, "name": name, "section": section, "teacher_id": teacher_id}
    return execute(backend().table("subjects").insert(data), "teacher", teacher_id, required=True)


def get_teacher_subjects(teacher_id):
    query = backend().table("subjects").select("*, subject_students(count), attendance_logs(timestamp)")
    subjects = execute(query.eq("teacher_id", teacher_id), "teacher", teacher_id)
    for sub in subjects:
        counts = sub.pop("subject_students", [])
        sub["total_students"] = counts[0]["count"] if counts else 0
        sub["total_classes"] = len({log["timestamp"] for log in sub.pop("attendance_logs", [])})
    return subjects


def find_subject(code):
    query = backend().table("subjects").select("subject_id,name,subject_code").eq("subject_code", code)
    return execute(query, "student")


def is_enrolled(student_id, subject_id):
    query = backend().table("subject_students").select("student_id").eq("subject_id", subject_id)
    return bool(execute(query.eq("student_id", student_id), "student", student_id))


def enrolled_students(subject_id, *, voice=False):
    fields = "student_id,name,voice_embedding" if voice else "student_id,name"
    query = backend().table("subject_students").select(f"students({fields})").eq("subject_id", subject_id)
    return execute(query, "teacher")


def enroll_student_to_subject(student_id, subject_id):
    data = {"student_id": student_id, "subject_id": subject_id}
    return execute(backend().table("subject_students").insert(data), "student", student_id, required=True)


def unenroll_student_to_subject(student_id, subject_id):
    query = backend().table("subject_students").delete().eq("student_id", student_id).eq("subject_id", subject_id)
    return execute(query, "student", student_id, required=True)


def get_student_subjects(student_id):
    query = backend().table("subject_students").select("*, subjects(*)").eq("student_id", student_id)
    return execute(query, "student", student_id)


def get_student_attendance(student_id):
    query = backend().table("attendance_logs").select("*, subjects(*)").eq("student_id", student_id)
    return execute(query, "student", student_id)


def create_attendance(logs):
    actor("teacher")
    return execute(backend().table("attendance_logs").insert(logs), "teacher", required=True)


def get_attendance_for_teacher(teacher_id):
    query = backend().table("attendance_logs").select("*, subjects!inner(*)").eq("subjects.teacher_id", teacher_id)
    return execute(query, "teacher", teacher_id)
