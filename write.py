# Django specific settings
import inspect
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
from django.db import connection
# Ensure settings are read
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()

from crud.models import *
from datetime import date


def write_instructors():
    # Add instructors
    # Create a user
    user_john = User(first_name = "John", last_name = "Doe", dob = date(1962, 7, 16))
    user_john.save()
    Instructor_john = Instructor(full_time = True, total_learners = 30050)
    # Update the user reference of instructor john to be user_ john
    instructor_john.user = user_john
    instructor_john.save()
    
