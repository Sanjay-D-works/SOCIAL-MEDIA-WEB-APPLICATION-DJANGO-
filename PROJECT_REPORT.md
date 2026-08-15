# Social Media Web Application - Full Project Report

## 1. Project Overview
This project is a Django-based social media application inspired by modern social networking platforms. The goal was to build a full-stack web app where users can sign up, create profiles, upload posts, follow other users, like posts, and explore content in a feed.

The application was upgraded to include a REST API layer, automated testing, optimization, Docker deployment, and CI/CD pipeline integration. This makes it suitable for both learning and interview presentation.

---

## 2. Problem Statement
Before the upgrade, the application had the core social media features, but it lacked:
- API support for mobile and external clients
- Automated test coverage for reliability
- Performance optimization for database queries
- Production deployment support through Docker
- Continuous integration through GitHub Actions

These gaps made the app less scalable, less maintainable, and less ready for real-world deployment.

---

## 3. Core Features Implemented
### User Authentication
- Sign up
- Sign in
- Sign out
- Profile creation automatically during registration

### Social Media Functionalities
- Create posts with image and caption
- Like/unlike posts
- Follow/unfollow users
- View user profiles and follower counts
- Search other users
- Feed based on followed accounts

### Backend Upgrades
- Django REST Framework APIs
- Test coverage using Django TestCase and APITestCase
- Query optimization using select_related and prefetch patterns
- Pagination for lists
- Docker and GitHub workflow configuration

---

## 4. Project Workflow and Architecture

### Frontend Layer
The app uses Django templates for the web interface:
- templates/index.html
- templates/profile.html
- templates/search.html
- templates/settings.html
- templates/signin.html
- templates/signup.html

These templates render HTML pages for normal users and are connected to Django views.

### Backend Layer
The backend uses:
- Django ORM
- Django authentication system
- REST framework

The key backend files are:
- core/models.py
- core/views.py
- core/api_views.py
- core/serializers.py
- core/urls.py
- social_media/settings.py

### Database Layer
The core database models are:
- User (built-in Django user model)
- Profile
- Post
- LikePost
- FollowersCount

These models allow users to maintain identity, social connections, and content.

---

## 5. Technologies Used and Why

### Django
Django is the main framework. It provides:
- MVC/MVT architecture
- User authentication
- ORM system
- URL routing
- Admin support

Why it was used:
- Fast backend development
- Easy integration with database models
- Suitable for social media apps

### Django REST Framework (DRF)
DRF is used to build APIs for posts, profiles, likes, and follows.

Why it was used:
- Standardized API development
- Serialization support
- Authentication and permissions
- Pagination support

### SQLite (Development)
The project uses SQLite for local development.

Why it was used:
- Easy setup for learning and testing
- Lightweight and suitable for small and medium projects

### PostgreSQL (Production-ready Docker Deployment)
The Docker deployment config uses PostgreSQL for production-like setup.

Why it was used:
- Scalable relational database
- More robust than SQLite in production
- Common in real-world deployment architectures

### Docker and Docker Compose
Used to containerize the project and run services together.

Why it was used:
- One-command deployment
- Consistent environment across machines
- Good for production demo and portfolio projects

### GitHub Actions
Used to automate testing on every push.

Why it was used:
- Helps maintain continuous integration
- Builds trust in project quality
- Good for professional development workflow

### Coverage.py
Used to measure test coverage.

Why it was used:
- Shows how much code is tested
- Helps identify risky areas
- Useful for quality reporting in interviews

---

## 6. Explain the Workflow of the Project

### Step 1: User Registration
When a user signs up:
1. Data is submitted from signup form
2. Django validates username and password
3. User object is created with Django auth system
4. A corresponding Profile row is created automatically
5. User is redirected to settings page to complete profile

### Step 2: Profile Setup
After login, the user can update:
- Bio
- Location
- Profile image

This profile data is stored in the Profile model linked to the Django User model.

### Step 3: Post Upload
When a user uploads a post:
1. The form receives caption and image
2. Post model creates a database entry
3. The post is associated with username
4. Post appears in the user feed and profile timeline

### Step 4: Like and Follow Actions
- LikePost model records who liked which post
- FollowersCount model records who follows whom
- These relationships are essential for feed logic and social behavior

### Step 5: Feed Generation
The feed is generated based on accounts the user follows:
- Current user is identified
- Followed usernames are retrieved
- Posts from those users are loaded
- Data is sorted by newest first

### Step 6: API Layer
After upgrade, the project exposes REST APIs for:
- profile information
- post management
- like toggling
- follow toggling

This is useful for frontend apps, mobile apps, or integrations.

### Step 7: Optimization
Performance was improved by reducing redundant queries:
- select_related for foreign key joins
- filtered query batching for follows and suggestions
- pagination for API list endpoints

This reduces N+1 query issues.

### Step 8: Testing and CI
Automated tests validate:
- login and signup flows
- CRUD endpoints
- permissions
- edge cases
- access control

The GitHub workflow runs these checks automatically on pushes and pull requests.

---

## 7. Key Project Files
### Models
- core/models.py

### Views
- core/views.py

### API Files
- core/api_views.py
- core/serializers.py

### URL Configuration
- core/urls.py
- social_media/urls.py

### Project Settings
- social_media/settings.py

### Deployment Files
- Dockerfile
- docker-compose.yml
- requirements.txt

### CI/CD
- .github/workflows/tests.yml

---

## 8. What Was Improved in the Upgrade

### 1. REST API Layer
This allows the project to act as a backend service. DRF serializers convert model objects into JSON and enforce validation.

### 2. Test Coverage
This ensures each feature is validated and prevents regressions.

### 3. Query Optimization
N+1 problems were reduced by loading related data efficiently. This improves speed and scalability.

### 4. Docker Setup
The project can now be run consistently using container-based deployment.

### 5. GitHub Actions
The repo now has automation for validation and checks.

---

## 9. Why This Project is Good for an Interview
This project demonstrates:
- End-to-end full-stack engineering
- Backend logic and database design
- Python and Django expertise
- API development using DRF
- Testing discipline
- Deployment mindset
- Performance optimization knowledge
- CI/CD familiarity

It is a perfect example of a modern developer project because it combines both product development and software engineering practices.

---

## 10. Interview Explanation Script
"This project is a social media web application built using Django. I implemented user authentication, profile management, posts, likes, following, and search features. I later upgraded it by adding a Django REST Framework API for scalable backend interaction, optimized database queries to improve performance, added automated tests to ensure quality, and configured Docker and GitHub Actions for deployment and CI/CD. The project reflects both product development and engineering best practices, which makes it suitable as a portfolio project and interview showcase."

---

## 11. ATS Resume Content
### Resume Summary
Django Developer with experience building full-stack social media applications using Python, Django, and REST APIs. Skilled in authentication, database modeling, API development, query optimization, testing, Docker deployment, and CI/CD integration. Strong understanding of building scalable and maintainable web applications with modern engineering practices.

### Technical Skills
- Python
- Django
- Django REST Framework
- SQLite/PostgreSQL
- HTML/CSS/JavaScript
- ORM and database modeling
- Git/GitHub
- Docker
- GitHub Actions
- Coverage and testing
- Query optimization

### Project Experience
- Developed a social media web application with user authentication, profile management, followers, likes, and posting features
- Built REST API endpoints using Django REST Framework for posts, profiles, likes, and follow actions
- Optimized queries using efficient Django ORM patterns to reduce N+1 problems and improve performance
- Added automated test suite using Django and DRF test tools to validate functionality and edge cases
- Configured Docker and Docker Compose for deployment and PostgreSQL integration
- Integrated GitHub Actions for CI/CD and automated test execution

---

## 12. Demo Instructions
To run the project locally:

1. Open terminal in the project folder
2. Create a virtual environment
3. Install dependencies from requirements.txt
4. Run database migrations
5. Start the server
6. Open the browser and use the app

Application features can be demonstrated via:
- Sign up new users
- Log in and update profile
- Create posts
- Like posts
- Follow other users
- Search profiles

---

## 13. Final Conclusion
This project demonstrates a complete software lifecycle: idea, implementation, optimization, testing, deployment, and automation. It is suitable for showcasing in interviews, demos, and portfolio work because it combines both functional app development and professional engineering practices.
