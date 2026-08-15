# Live Demo Guide

## Demo Login Accounts
After seeding the database, use the following sample accounts:

- Username: demo_1, Password: Demo@1234
- Username: demo_2, Password: Demo@1234
- Username: demo_3, Password: Demo@1234
- ...
- Username: demo_40, Password: Demo@1234

## How to create demo users
Run the following command in the project folder:

```bash
python manage.py seed_demo_users
```

## How to run the app
```bash
python manage.py migrate
python manage.py runserver
```

## Demo Flow
1. Open the login page.
2. Log in with one of the demo users.
3. Visit the home feed.
4. Check the user profile page.
5. Follow another user.
6. Like a post.
7. Search for users.
8. Update profile details in settings.
9. Demonstrate the API layer using DRF endpoints.

## API Demo Examples
- http://127.0.0.1:8000/api/posts/
- http://127.0.0.1:8000/api/profiles/
- http://127.0.0.1:8000/api/follow/
- http://127.0.0.1:8000/api/likes/

## Interview Talking Points
- User registration and profile setup flow
- Social features: follow, like, feed generation
- Database optimization with ORM efficiency
- API architecture with DRF
- Automated testing and CI/CD pipeline
- Docker deployment readiness
