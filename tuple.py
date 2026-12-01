seasons = ('spring', 'summer', 'autumn', 'winter')
print(seasons)
print(seasons[1])
print(seasons[-2])
# seasons[0] = 'zima'
# seasons.append('zima')
print(len(seasons))
for season in seasons:
    print(season)

print('spring' in seasons)
print('apple' in seasons)

middles = seasons[1:2]
print(middles)
print(seasons)

lst = list(seasons)
print(lst)