import json

purchase = {}

with open('purchase_log.txt', 'r', encoding='utf-8') as file:
    for row in file:
        tmp = json.loads(row)
        purchase[tmp['user_id']] = tmp['category']

with open ('visit_log.csv', 'r', encoding='utf-8') as file:
    with open ('funnel.csv', 'w', encoding='utf-8') as funnel:
        for row in file: 
            line = row.strip().split(',') 
            if line[0] in purchase:
                line.append(purchase[line[0]])
            funnel.write(','.join(line) + '\n')