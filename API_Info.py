from canvasapi import Canvas

API_URL = 'https://nsc.test.instructure.com'
API_KEY = 'KEY'
COURSE_ID = 0

canvas = Canvas(API_URL, API_KEY)
course = canvas.get_course(COURSE_ID)