#set.add()

N = int(input())

country_names = set()

for i in range(N):
    country_name = input()
    country_names.add(country_name)
    #t = len(country_name)
    
print(len(country_names))
