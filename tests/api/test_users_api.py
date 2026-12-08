
import unittest

from app import create_app, db
from app.models import User
from config import Config


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = 'test-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite://'
    ELASTICSEARCH_URL = None


class UsersAPITestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app(TestConfig)
        self.app_context = self.app.app_context()
        self.app_context.push()

        db.create_all()
        self.client = self.app.test_client()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_create_user(self):
        response = self.client.post('/api/users', json={
            'username': 'testuser',
            'email': 'testuser@example.com',
            'password': 'password123'
        })

        self.assertEqual(response.status_code, 201)

        data = response.get_json()
        self.assertEqual(data['username'], 'testuser')
        self.assertIn('id', data)
        self.assertNotIn('password', data)

        user = db.session.scalar(
            db.select(User).where(User.username == 'testuser')
        )
        self.assertIsNotNone(user)
        self.assertTrue(user.check_password('password123'))

    def test_create_user_missing_fields(self):
        response = self.client.post('/api/users', json={
            'username': 'testuser'
        })

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.get_json()['message'],
            'must include username, email and password fields'
        )

    def test_create_user_duplicate_username(self):
        user = User(
            username='existing',
            email='existing@example.com'
        )
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()

        response = self.client.post('/api/users', json={
            'username': 'existing',
            'email': 'another@example.com',
            'password': 'password123'
        })

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.get_json()['message'],
            'please use a different username'
        )

    def test_create_user_duplicate_email(self):
        user = User(
            username='existing',
            email='existing@example.com'
        )
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()

        response = self.client.post('/api/users', json={
            'username': 'another',
            'email': 'existing@example.com',
            'password': 'password123'
        })

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.get_json()['message'],
            'please use a different email address'
        )


    def create_test_user(self, username='testuser',
                         email='testuser@example.com',
                         password='password123'):
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user

    def get_auth_token(self, username='testuser',
                       password='password123'):
        response = self.client.post(
            '/api/tokens',
            headers={
                'Authorization': 'Basic ' +
                __import__('base64').b64encode(
                    f'{username}:{password}'.encode()
                ).decode()
            }
        )
        self.assertEqual(response.status_code, 200)
        return response.get_json()['token']

    def test_get_token_with_valid_credentials(self):
        self.create_test_user()

        response = self.client.post(
            '/api/tokens',
            headers={
                'Authorization': 'Basic ' +
                __import__('base64').b64encode(
                    b'testuser:password123'
                ).decode()
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn('token', response.get_json())

    def test_get_token_with_invalid_credentials(self):
        self.create_test_user()

        response = self.client.post(
            '/api/tokens',
            headers={
                'Authorization': 'Basic ' +
                __import__('base64').b64encode(
                    b'testuser:wrongpassword'
                ).decode()
            }
        )

        self.assertEqual(response.status_code, 401)

    def test_get_user_with_valid_token(self):
        user = self.create_test_user()
        token = self.get_auth_token()

        response = self.client.get(
            f'/api/users/{user.id}',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['username'], 'testuser')

    def test_get_user_without_token(self):
        user = self.create_test_user()

        response = self.client.get(f'/api/users/{user.id}')

        self.assertEqual(response.status_code, 401)

    def test_update_own_profile(self):
        user = self.create_test_user()
        token = self.get_auth_token()

        response = self.client.put(
            f'/api/users/{user.id}',
            json={'about_me': 'Updated through API'},
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.get_json()['about_me'],
            'Updated through API'
        )

    def test_update_another_user_profile_forbidden(self):
        user = self.create_test_user()
        another_user = self.create_test_user(
            username='another',
            email='another@example.com'
        )
        token = self.get_auth_token()

        response = self.client.put(
            f'/api/users/{another_user.id}',
            json={'about_me': 'Unauthorized change'},
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 403)

    def test_revoke_token(self):
        self.create_test_user()
        token = self.get_auth_token()

        response = self.client.delete(
            '/api/tokens',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 204)

        response_after_revoke = self.client.get(
            '/api/users/1',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response_after_revoke.status_code, 401)

    def test_get_followers(self):
        user = self.create_test_user()
        follower = self.create_test_user(
            username='follower',
            email='follower@example.com'
        )
        follower.follow(user)
        db.session.commit()

        token = self.get_auth_token()

        response = self.client.get(
            f'/api/users/{user.id}/followers',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data['items']), 1)
        self.assertEqual(data['items'][0]['username'], 'follower')

    def test_get_following(self):
        user = self.create_test_user()
        followed = self.create_test_user(
            username='followed',
            email='followed@example.com'
        )
        user.follow(followed)
        db.session.commit()

        token = self.get_auth_token()

        response = self.client.get(
            f'/api/users/{user.id}/following',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data['items']), 1)
        self.assertEqual(data['items'][0]['username'], 'followed')

    def test_get_users_pagination(self):
        self.create_test_user()
        self.create_test_user(
            username='second',
            email='second@example.com'
        )
        self.create_test_user(
            username='third',
            email='third@example.com'
        )

        token = self.get_auth_token()

        response = self.client.get(
            '/api/users?page=1&per_page=2',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(len(data['items']), 2)
        self.assertEqual(data['_meta']['page'], 1)
        self.assertEqual(data['_meta']['per_page'], 2)
        self.assertEqual(data['_meta']['total_items'], 3)

    def test_get_followers_user_not_found(self):
        self.create_test_user()
        token = self.get_auth_token()

        response = self.client.get(
            '/api/users/999/followers',
            headers={'Authorization': f'Bearer {token}'}
        )

        self.assertEqual(response.status_code, 404)



if __name__ == '__main__':
    unittest.main()
