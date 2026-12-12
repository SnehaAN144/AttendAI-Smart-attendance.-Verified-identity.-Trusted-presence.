"""Offline tests with real bcrypt and the installed PostgREST request builder."""
import unittest
from unittest.mock import patch
from types import SimpleNamespace

import httpx
import numpy as np
from postgrest import SyncPostgrestClient
from postgrest.exceptions import APIError
from postgrest._sync.request_builder import SyncQueryRequestBuilder
from streamlit.testing.v1 import AppTest

from src.database import config, db
from src.screens.teacher_screen import register_teacher
from src.pipelines import face_pipeline, voice_pipeline


def response(*rows):
    return SimpleNamespace(data=list(rows))


def failure(code):
    return APIError(dict(code=code, message="sensitive detail", details=None, hint=None))


class BackendTests(unittest.TestCase):
    def setUp(self):
        client = SyncPostgrestClient("https://offline.invalid")
        self.enterContext(patch.object(db, "backend", return_value=client))
        self.send = self.enterContext(patch.object(SyncQueryRequestBuilder, "execute", autospec=True))

    def test_registration_and_login(self):
        profile = dict(teacher_id=1, username="test", name="Test")
        self.send.side_effect = [response(), response(profile)]
        self.assertTrue(register_teacher(" test ", "Test", "sample", "sample")[0])
        req = self.send.call_args.args[0].request
        self.assertEqual(req.headers["x-attend-role"], "credentials")
        self.assertNotIn("password", req.params["select"])
        hashed = req.json["password"]
        self.assertTrue(hashed.startswith("$2"))
        self.assertTrue(db.check_pass("sample", hashed))
        self.send.side_effect = None
        self.send.return_value = response(dict(profile, password=hashed))
        self.assertEqual(db.teacher_login("test", "sample"), profile)
        self.assertIsNone(db.teacher_login("test", "wrong"))

    def test_validation(self):
        for args in [(" ", "A", "x", "x"), ("u", "A", "x", "y"), ("u", "A", "x"*73, "x"*73)]:
            self.assertFalse(register_teacher(*args)[0])
        self.send.assert_not_called()

    def test_duplicate_and_race(self):
        self.send.return_value = response(dict(username="u"))
        self.assertIn("taken", register_teacher("u", "A", "x", "x")[1])
        self.send.side_effect = [response(), failure("23505")]
        with self.assertLogs("attendai"):
            self.assertIn("taken", register_teacher("u", "A", "x", "x")[1])

    def test_errors(self):
        for err, label in [(failure("42501"), "Access denied"), (httpx.ConnectError("sensitive detail"), "Cannot reach"),
                           (config.ConfigurationError(), "authentication")]:
            self.send.side_effect = err
            with self.assertLogs("attendai") as logs:
                ok, message = register_teacher("u", "A", "x", "x")
            self.assertFalse(ok)
            self.assertIn(label, message)
            self.assertNotIn("sensitive detail", message + str(logs.output))

    def test_student(self):
        self.send.return_value = response(dict(student_id=3, name="Test"))
        self.assertEqual(db.create_student("Test", np.array([0.5]), [0.2])[0]["student_id"], 3)
        req = self.send.call_args.args[0].request
        self.assertEqual(req.json["face_embedding"], [0.5])
        self.assertEqual(req.params["select"], "student_id,name")
        self.send.return_value = response()
        with self.assertRaises(config.EmptyResponse):
            db.create_student("Test", [1])
        with self.assertRaises(ValueError):
            db.create_student("Test", [float("nan")])

    def test_scope(self):
        state = dict(user_role="teacher", is_logged_in=True, teacher_data=dict(teacher_id=7))
        with patch.object(config.st, "session_state", state):
            for action in (db.get_teacher_subjects, db.get_attendance_for_teacher, db.get_student_attendance):
                with self.assertRaises(PermissionError):
                    action(8)
            self.send.assert_not_called()
            self.send.return_value = response()
            db.get_teacher_subjects(7)
            headers = self.send.call_args.args[0].request.headers
            self.assertEqual(headers["x-attend-id"], "7")
            db.check_teacher_exists("test")
            self.assertNotIn("x-attend-id", self.send.call_args.args[0].request.headers)

    def test_enrollment_and_history(self):
        state = dict(user_role="student", is_logged_in=True, student_data=dict(student_id=3))
        with patch.object(config.st, "session_state", state):
            self.send.return_value = response(dict(student_id=3, subject_id=2))
            self.assertTrue(db.enroll_student_to_subject(3, 2))
            self.assertTrue(db.is_enrolled(3, 2))
            self.assertTrue(db.get_student_attendance(3))
            self.assertTrue(db.unenroll_student_to_subject(3, 2))
            with self.assertRaises(PermissionError):
                db.create_attendance([{}])

    def test_attendance_and_counts(self):
        state = dict(user_role="teacher", is_logged_in=True, teacher_data=dict(teacher_id=7))
        with patch.object(config.st, "session_state", state):
            self.send.return_value = response(dict(subject_students=[dict(count=2)],
                attendance_logs=[dict(timestamp="t"), dict(timestamp="t")]))
            row = db.get_teacher_subjects(7)[0]
            self.assertEqual((row["total_students"], row["total_classes"]), (2, 1))
            log = dict(subject_id=1, student_id=3, timestamp="2026-01-01T00:00:00", is_present=True)
            self.send.return_value = response(log)
            self.assertEqual(db.create_attendance([log]), [log])
            self.assertEqual(self.send.call_args.args[0].request.headers["x-attend-id"], "7")
            self.assertEqual(db.get_attendance_for_teacher(7), [log])
            self.assertEqual(self.send.call_args.args[0].request.params["subjects.teacher_id"], "eq.7")

    def test_synthetic_recognition(self):
        model = dict(clf=None, X=[np.array([1., 0.])], y=[3])
        with patch.object(face_pipeline, "get_trained_model", return_value=model), patch.object(
                face_pipeline, "get_face_embeddings", return_value=model["X"]):
            self.assertEqual(face_pipeline.predict_attendance(None)[0], {3: True})
        self.assertEqual(voice_pipeline.identify_speaker([1., 0.], {3: [1., 0.]})[0], 3)

    def test_teacher_flow(self):
        app = AppTest.from_file("app.py", default_timeout=60).run()
        def click(label):
            next(b for b in app.button if b.label == label).click().run()
            self.assertFalse(app.exception or app.error)
        click("Teacher Portal")
        click("Register Instead")
        profile = dict(teacher_id=7, name="Test", username="test")
        self.send.side_effect = [response(), response(profile)]
        for field, value in zip(app.text_input, ["test", "Test", "sample", "sample"]):
            field.input(value)
        click("Register now")
        self.send.side_effect = None
        self.send.return_value = response(dict(profile, password=db.hash_pass("sample")))
        subjects = [dict(name=n, subject_id=i, subject_code=n, section="A", total_students=0, total_classes=0) for i,n in enumerate(["Math","Art"],1)]
        with patch("src.screens.teacher_screen.get_teacher_subjects", return_value=subjects):
            app.text_input[0].input("test")
            app.text_input[1].input("sample")
            click("Login")
            self.assertNotIn("password", app.session_state.teacher_data)
            click("Manage Subjects")
            self.assertEqual(sum(b.label.startswith("Share Code") for b in app.button), 2)
            click("Logout")
            self.assertNotIn("teacher_data", app.session_state)

    def test_student_portal(self):
        app = AppTest.from_file("app.py", default_timeout=60).run()
        app.button[0].click().run()
        self.assertTrue(app.get("camera_input"))
        app.session_state.student_data = dict(student_id=3, name="Test")
        app.session_state.is_logged_in = True
        app.session_state.user_role = "student"
        courses = response(*(dict(subjects=dict(subject_id=i,name=n,subject_code=n,section="A"))
                             for i,n in enumerate(["Math","Art"],1)))
        self.send.side_effect = [courses, response(), response(dict(subject_id=1,name="Math")), response()]
        app.query_params["join-code"] = "Math"
        app.run()
        self.assertFalse(app.exception or app.error)
        self.assertIn("Yes enroll now!", [b.label for b in app.button])
        self.assertEqual(sum((b.key or "").startswith("unenroll_") for b in app.button), 2)


if __name__ == "__main__":
    unittest.main()
