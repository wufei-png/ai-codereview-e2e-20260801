import unittest

from app import can_delete


class AuthorizationTests(unittest.TestCase):
    def test_admin_and_editor_can_delete(self):
        self.assertTrue(can_delete("admin"))
        self.assertTrue(can_delete(" editor "))

    def test_viewer_cannot_delete(self):
        self.assertFalse(can_delete("viewer"))


if __name__ == "__main__":
    unittest.main()
