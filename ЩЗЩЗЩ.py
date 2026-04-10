import pickle
from operator import itemgetter




with open('data.pickle', 'rb') as f:
    data = pickle.load(f)




end_data = []
view_count = 0
for i in data:
    text_data = text.split('\n')
    title = text_data[1]
    view_count = text_data[2]
    number = views.split(' ')[0]
    if 'млн' in number:
        number = float(number.replace('', '')) * 1000
    else:
        number = int(number)
    view_count += views
    end_data.append([title, views])








end_data = sorted(end_data, key=itemgetter(1), reverse=True)
file_data = '\n'.join([f'{i[0]} - {i[1]}' for i in end_data])
with open('', 'w', encoding='utf-8') as f:
    f.write(file_data)