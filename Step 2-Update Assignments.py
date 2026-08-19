from API_Info import course
from util import dict_match, local_date_time_to_ztime, paginated_to_dict

import csv
import json

## Get Assignments 
assignments = paginated_to_dict(course.get_assignments())

## Begin Updating
with open(f'{course.id}-assignments.csv', 'r') as in_file:
    reader = csv.reader(in_file)
    header = next(reader)

    for row in reader:
        assignment_name = row[0]
        unlock_date = row[1]
        unlock_time = row[2]
        due_date = row[3]
        due_time = row[4]
        lock_date = row[5]
        lock_time = row[6]

        ## Set midnight times for non-existent times
        if unlock_time == '':
            unlock_time = '23:59'
        if due_time == '':
            due_time = '23:59'
        if lock_time == '':
            lock_time = '23:59'

        ## Create z_time objects
        if unlock_date:
            unlock_ztime = local_date_time_to_ztime(unlock_date, unlock_time)
        else:
            unlock_ztime = ''

        if due_date:
            due_ztime = local_date_time_to_ztime(due_date, due_time)
        else:
            due_ztime = ''

        if lock_date:
            lock_ztime = local_date_time_to_ztime(lock_date, lock_time)
        else:
            lock_ztime = ''

        ## Update as needed
        assignment_id = dict_match(assignments, 'name', assignment_name)[0]
        assignment = course.get_assignment(assignment_id)
        assignment.edit(
            assignment = {
                'unlock_at': unlock_ztime,
                'due_at': due_ztime,
                'lock_at': lock_ztime,
            }
        )
        print(f'"{assignment.name}" updated')

## Get Updated Assignments 
assignments = paginated_to_dict(course.get_assignments())

## Dump assignment data to local JSON file
with open(f'{course.id}-assignments.json', 'w') as out_file:
    out_file.write(json.dumps(assignments, indent=4))
