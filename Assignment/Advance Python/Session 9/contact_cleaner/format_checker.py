import re
def is_valid_pin(text):
    pattern = r'^[1-9][0-9]{5}$'
    return bool(re.match(pattern, text))
def find_mobile(text):
    pattern = r'(?<![0-9])(?:\+91)?[6-9][0-9]{9}(?![0-9])'
    result = re.search(pattern, text)
    if result:
        return result.group()
    return None
