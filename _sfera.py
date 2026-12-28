import json
answer = 0
with open('data.json', 'r', encoding='utf-8') as file:
    data_dict = json.load(file)
    for i in data_dict:
        answer = answer + i['estimation']
print(answer / 3600 / 8)