#!/usr/bin/env python
"""Simple test runner without Django migrations to verify API works."""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'social_media.settings')
sys.path.insert(0, os.path.dirname(__file__))

if __name__ == '__main__':
    django.setup()
    from django.test import TestLoader, TextTestRunner
    loader = TestLoader()
    suite = loader.discover('core', pattern='test*.py')
    runner = TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
