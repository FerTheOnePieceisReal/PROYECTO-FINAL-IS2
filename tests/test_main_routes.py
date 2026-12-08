import unittest
from unittest.mock import patch

from app import create_app, db
from app.models import User, Post, Message, Notification
from config import Config


class TestConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = 'sqlite://'
    ELASTICSEARCH_URL = None


class TestMainRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app(TestConfig)
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

        user = User(username='joaquin', email='joaquin@example.com')
        user.set_password('clave123')
        db.session.add(user)
        db.session.commit()
        self.user_id = user.id

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def login(self):
        return self.client.post('/auth/login', data={
            'username': 'joaquin',
            'password': 'clave123'
        })

    @patch('app.main.routes.detect', return_value='en')
    def test_authenticated_user_can_publish_post(self, mock_detect):
        self.login()

        response = self.client.post('/index', data={
            'post': 'Hello world'
        })

        self.assertEqual(response.status_code, 302)

        post = db.session.scalar(db.select(Post))
        self.assertIsNotNone(post)
        self.assertEqual(post.body, 'Hello world')
        self.assertEqual(post.language, 'en')
        self.assertEqual(post.user_id, self.user_id)

    def test_empty_post_is_not_published(self):
        self.login()

        response = self.client.post('/index', data={'post': ''})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(db.session.scalar(db.select(db.func.count()).select_from(Post)), 0)

    def test_unauthenticated_user_is_redirected(self):
        response = self.client.get('/index')

        self.assertEqual(response.status_code, 302)
        self.assertIn('/auth/login', response.location)

    def test_explore_displays_posts(self):
        self.login()

        user = db.session.get(User, self.user_id)
        post = Post(body='Post para explorar', author=user)
        db.session.add(post)
        db.session.commit()

        response = self.client.get('/explore')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Post para explorar', response.data)

    def test_user_profile_displays_posts(self):
        self.login()

        user = db.session.get(User, self.user_id)
        post = Post(body='Post del perfil', author=user)
        db.session.add(post)
        db.session.commit()

        response = self.client.get('/user/joaquin')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Post del perfil', response.data)
        self.assertIn(b'joaquin', response.data)

    def test_user_popup_displays_profile(self):
        self.login()

        response = self.client.get('/user/joaquin/popup')

        self.assertEqual(response.status_code, 200)
        self.assertIn(b'joaquin', response.data)

    def test_follow_user(self):
        self.login()

        user = User(username='maria', email='maria@example.com')
        user.set_password('clave123')
        db.session.add(user)
        db.session.commit()

        response = self.client.post('/follow/maria')

        self.assertEqual(response.status_code, 302)

        current_user = db.session.get(User, self.user_id)
        self.assertTrue(current_user.is_following(user))

    def test_follow_nonexistent_user(self):
        self.login()

        response = self.client.post('/follow/inexistente')

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, '/index')

    def test_follow_self(self):
        self.login()

        response = self.client.post('/follow/joaquin')

        self.assertEqual(response.status_code, 302)
        self.assertIn('/user/joaquin', response.location)

    def test_unfollow_user(self):
        self.login()

        user = User(username='maria', email='maria@example.com')
        user.set_password('clave123')
        db.session.add(user)
        db.session.commit()

        current_user = db.session.get(User, self.user_id)
        current_user.follow(user)
        db.session.commit()

        response = self.client.post('/unfollow/maria')

        self.assertEqual(response.status_code, 302)
        self.assertFalse(current_user.is_following(user))

    def test_unfollow_nonexistent_user(self):
        self.login()

        response = self.client.post('/unfollow/inexistente')

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, '/index')

    def test_unfollow_self(self):
        self.login()

        response = self.client.post('/unfollow/joaquin')

        self.assertEqual(response.status_code, 302)
        self.assertIn('/user/joaquin', response.location)

    def test_follow_invalid_form(self):
        self.login()

        response = self.client.post('/follow/maria', data={
            'csrf_token': 'invalid'
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, '/index')

    def test_search_invalid_form_redirects_to_explore(self):
        self.login()

        response = self.client.get('/search')

        self.assertEqual(response.status_code, 302)
        self.assertIn('/explore', response.location)

    @patch('app.main.routes.Post.search', return_value=([], 0))
    def test_search_valid_form(self, mock_search):
        self.login()

        response = self.client.get('/search?q=python')

        self.assertEqual(response.status_code, 200)
        mock_search.assert_called_once()

    def test_send_message_page_loads(self):
        self.login()

        user = User(username='maria', email='maria@example.com')
        user.set_password('clave123')
        db.session.add(user)
        db.session.commit()

        response = self.client.get('/send_message/maria')

        self.assertEqual(response.status_code, 200)

    def test_send_message_successfully(self):
        self.login()

        user = User(username='maria', email='maria@example.com')
        user.set_password('clave123')
        db.session.add(user)
        db.session.commit()

        response = self.client.post('/send_message/maria', data={
            'message': 'Hola Maria'
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            db.session.scalar(db.select(db.func.count()).select_from(Message)),
            1
        )

    def test_messages_page_loads(self):
        self.login()

        response = self.client.get('/messages')

        self.assertEqual(response.status_code, 200)

    def test_notifications_returns_empty_list(self):
        self.login()

        response = self.client.get('/notifications')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, [])

    def test_notifications_returns_user_notifications(self):
        self.login()

        user = db.session.get(User, self.user_id)
        user.add_notification('test_notification', {'message': 'Hola'})
        db.session.commit()

        response = self.client.get('/notifications')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 1)
        self.assertEqual(
            response.json[0]['data']['message'], 'Hola'
        )

    @patch('app.main.routes.translate', return_value='Hello')
    def test_translate_text(self, mock_translate):
        self.login()

        response = self.client.post('/translate', json={
            'text': 'Hola',
            'source_language': 'es',
            'dest_language': 'en'
        })

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['text'], 'Hello')
        mock_translate.assert_called_once_with('Hola', 'es', 'en')

    @patch('app.models.User.launch_task')
    @patch('app.models.User.get_task_in_progress', return_value=None)
    def test_export_posts_launches_task(self, mock_task, mock_launch):
        self.login()

        response = self.client.get('/export_posts')

        self.assertEqual(response.status_code, 302)
        mock_launch.assert_called_once()

    @patch('app.models.User.launch_task')
    @patch('app.models.User.get_task_in_progress', return_value=object())
    def test_export_posts_when_task_is_in_progress(
            self, mock_task, mock_launch):
        self.login()

        response = self.client.get('/export_posts')

        self.assertEqual(response.status_code, 302)
        mock_launch.assert_not_called()

if __name__ == '__main__':
    unittest.main()