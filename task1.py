import json

dict={}
with open('purchase_log.txt', encoding='utf-8') as file:
    for line in file:
        line = line.strip()
        dict_n = json.loads(line)
        key = dict['user_id']
        value = dict['category']
        if key != 'user_id':
            dict.setdefault(key, value)
