@echo off
cd /d D:\SOCIAL-MEDIA-WEB-APPLICATION-DJANGO-
echo Current directory: %cd%
echo.
echo Git status:
git status --short
echo.
git log --oneline -1
