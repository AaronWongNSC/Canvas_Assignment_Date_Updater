from API_Info import course
from util import paginated_to_dict, split_ztime

import json

## Get assignments
assignments = paginated_to_dict(course.get_assignments())

## Dump assignment data to local JSON file
with open(f'{course.id}-assignments.json', 'w') as out_file:
    out_file.write(json.dumps(assignments, indent=4))

## Create CSV file
with open(f'{course.id}-assignments.csv', 'w') as out_file:
    out_file.write('Assignment Name,Unlock Date,Unlock Time,Due Date,Due Time,Lock Date,Lock Time\n')

    for assignment, assignment_contents in assignments.items():
        assignment_name = assignment_contents['name']

        if assignment_contents['unlock_at']:
            unlock_date, unlock_time = split_ztime(assignment_contents['unlock_at'])
        else:
            unlock_date, unlock_time = '', ''

        if assignment_contents['due_at']:
            due_date, due_time = split_ztime(assignment_contents['due_at'])
        else:
            due_date, due_time = '', ''

        if assignment_contents['lock_at']:
            lock_date, lock_time = split_ztime(assignment_contents['lock_at'])
        else:
            lock_date, lock_time = '', ''

        out_file.write(
            f'{assignment_name},{unlock_date},{unlock_time},{due_date},{due_time},{lock_date},{lock_time}\n'
        )