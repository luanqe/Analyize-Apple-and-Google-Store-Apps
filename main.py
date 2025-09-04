from csv import reader
from sys import api_version


def open_file(filename):
    opened_file = open(filename, encoding = "utf8")
    read_file = reader(opened_file)

    return list(read_file)

applestore = open_file("C:\\Users\\Luan\\Desktop\\Dev\\dataproject\\db\\AppleStore.csv")
googlestore = open_file("C:\\Users\\Luan\\Desktop\\Dev\\dataproject\\db\\googleplaystore.csv")

del googlestore[10473] #delete because this had only 12 rows instead of 13 https://www.kaggle.com/datasets/lava18/google-play-store-apps/discussion/164101

def explore_data(dataset, start, end, rows_and_columns=False):
    dataset_slice = dataset[start:end]
    for row in dataset_slice:
        print(row)
    if rows_and_columns:
        print('Number of rows:', len(dataset))
        print('Number of columns:', len(dataset[0]))

unique_apps = []
duplicate_apps = []

def check_duplicates(dataset):
    count = 0
    for app in dataset:
        name = app[0]
        if name in unique_apps:
            duplicate_apps.append(name)
            count += 1
        else:
            unique_apps.append(name)
    return count

count = check_duplicates(googlestore)
#print(f"Five examples of duplicate apps: {duplicate_apps[1:5]}")
#print(f"Total number of duplicate apps: {count}") #1181 duplicate apps

reviews_max = {}

for app in googlestore[1:]:
    name = app[0]
    number_reviews = float(app[3])

    if name in reviews_max and reviews_max[name] < number_reviews:
        reviews_max[name] = number_reviews
    if name not in reviews_max:
        reviews_max[name] = number_reviews

#print("Expected length: ", len(googlestore[1:]) - 1181)
#print("Actual length:", len(reviews_max))

#print(reviews_max["Instagram"]) #66577446.0

google_clean = []
already_added = []

for app in googlestore[1:]:
    name = app[0]
    number_reviews = float(app[3])

    if number_reviews == reviews_max[name] and name not in already_added:
        google_clean.append(app)
        already_added.append(name)

def check_characters(string):
    count = 0
    for character in string:
        if ord(character) > 127:
            count += 1
            if count > 3:
                return False
    return True

google_english = []
apple_english = []

def filter_english_non_english(dataset, datalist):
    not_english = 0
    for app in dataset:
        name = app[0]
        if check_characters(name):
            datalist.append(app)
        else:
            not_english += 1

filter_english_non_english(google_clean, google_english)
filter_english_non_english(applestore, apple_english)

#print(len(google_english))
#print(len(apple_english))

google_free_apps = []
apple_free_apps = []

def check_free_apps(dataset,datalist, index):
    for app in dataset:
        price = app[index]

        if price == '0' or price == '0.0' or price == "Free" or price == "FREE" or price == "free":
            datalist.append(app)

check_free_apps(google_english, google_free_apps, 7)
check_free_apps(apple_english, apple_free_apps, 5)

#print(len(google_free_apps))
#print(len(apple_free_apps))

def freq_table(dataset, index):
    counted_apps = {}
    for app in dataset:
        value = app[index]
        if value not in counted_apps:
            counted_apps[value] = 1
        else:
            counted_apps[value] += 1
    #print(counted_apps)
    return counted_apps
    #return to_percentage(counted_apps)

def to_percentage(counted_dict):
    total = 0
    for key in counted_dict:
         total += counted_dict[key]
    for key in counted_dict:
        counted_dict[key] = (counted_dict[key] / total) * 100
    return counted_dict

def display_table(dataset, index):
    table = freq_table(dataset, index)
    table_display = []
    for key in table:
        key_val_as_tuple = (table[key], key)
        table_display.append(key_val_as_tuple)

    table_sorted = sorted(table_display, reverse = True)
    for entry in table_sorted:
        print(entry[1], ':', entry[0])

#print("Google Categories:")
#display_table(google_free_apps, 1) #category

#print("Google Genres:")
#display_table(google_free_apps, 9) #genres

#print("Apple Categories:")
#display_table(apple_free_apps, 12) #prime genre

#google: Index: 5 "Installs"

apple_table = freq_table(apple_free_apps, 12)

#rating_count_tot Index 6

total_apps = []

for genre in apple_table:
    total = 0
    len_genre = 0

    for app in apple_free_apps:
        genre_app = app[12]
        if genre_app == genre:
            user_ratings = float(app[6])
            total += user_ratings
            len_genre += 1
    avg_number_user_ratings = total / len_genre

    key_tuple = (avg_number_user_ratings, genre)
    total_apps.append(key_tuple)

table_sorted = sorted(total_apps, reverse = True)
for index in table_sorted:
    print(index[1], ':', index[0])

google_category = freq_table(google_free_apps, 1)

for category in google_category:
    total = 0
    len_category = 0

    for app in google_free_apps:
        category_app = app[1]
        if category_app == category:
            installs = app[5]
            installs = installs.replace('+', '')
            installs = installs.replace(',', '')
            installs = float(installs)
            total += installs
            len_category += 1
    avg_number_installs = total / len_category
    key_tuple = (avg_number_installs, category)
    #total_apps.append(key_tuple)

#table_sorted = sorted(total_apps, reverse=True)
#for index in table_sorted:
    #print(index[1], ':', index[0])






















