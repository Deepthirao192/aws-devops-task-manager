import unittest
import tempfile
import os
from app import app

class TaskManagerTest(unittest.TestCase):

    def setUp(self):
        self.db_fd, app.config['TEST_DB'] = tempfile.mkstemp()
        global_db = "/data/tasks.db"
        import app as app_module
        app_module.DB = app.config['TEST_DB']
        app.config['TESTING'] = True
        self.client = app.test_client()

    def tearDown(self):
        import app as app_module
        app_module.DB = "/data/tasks.db"
        os.close(self.db_fd)
        os.unlink(app.config['TEST_DB'])

    def test_homepage_loads(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'My Task Manager', response.data)

    def test_add_task(self):
        response = self.client.post('/add', data={'task': 'Learn Docker'})
        self.assertEqual(response.status_code, 302)

        response = self.client.get('/')
        self.assertIn(b'Learn Docker', response.data)

if __name__ == '__main__':
    unittest.main()
