from canvasapi.paginated_list import PaginatedList

from datetime import datetime
from zoneinfo import ZoneInfo

def dict_match(search_dict:dict, search_key:str, target_value:str) -> list:
    """
    Searches a dictionary by key and returns a list of matching key.
    """
    return [key for key, contents in search_dict.items()
            if contents[search_key] == target_value]


def local_date_time_to_ztime(date:str, time:str, tz = ZoneInfo('America/Los_Angeles')):
    """
    Convert a local date (MM/DD/YYYY) and local 24-hour time (HH:MM) to a z-time string.
    """
    month, day, year = date.split('/')
    hour, minute = time.split(':')
    local_datetime = datetime(year=int(year), month=int(month), day=int(day), hour=int(hour), minute=int(minute))
    return local_datetime.astimezone(ZoneInfo('UTC')).isoformat().replace('+00:00', 'Z')

def paginated_to_dict(paginated: PaginatedList, id:str = 'id') -> dict:
    """
    Converts a PaginatedList into a dictionary whose keys are the object IDs
    and whose contents are the Canvas objects.
    """
    p_dict = {}
    for object in paginated:
        p_dict[object.__dict__[id]] = {
            key: item for key, item in object.__dict__.items()
            if key != '_requester' and not(key.endswith('_date'))
        }
    return p_dict

def split_ztime(z_time: str, tz = ZoneInfo('America/Los_Angeles')) -> list:
    """
    Convert a z-time string into a timezone aware date string of the form MM/DD/YYYY and 
    a 24-hour time string of the form HH:MM.
    """
    utc_datetime = datetime.fromisoformat(z_time.replace('Z', '+00:00')).replace(tzinfo=ZoneInfo('UTC'))
    local_iso = utc_datetime.astimezone(tz).isoformat()
    local_date = '/'.join([local_iso[5:7], local_iso[8:10], local_iso[0:4]])
    local_time = local_iso[11:16]
    return local_date, local_time
