from canvasapi import Canvas

with open('canvas_url.txt', 'r') as in_file:
    API_URL = in_file.read().strip()

with open('api_key.txt', 'r') as in_file:
    API_KEY = in_file.read().strip()

with open('course_id.txt', 'r') as in_file:
    COURSE_ID = int(in_file.read().strip())

canvas = Canvas(API_URL, API_KEY)
course = canvas.get_course(COURSE_ID)