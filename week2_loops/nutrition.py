"""
prompts users to input a fruit's name (case-insensitively)
outputs the number of calories in one portion of that fruit, per the FDA’s poster for fruits, which is also available as text.

Capitalization aside, assume that users will input fruits exactly as written in the poster (called calories e.g., strawberries, not strawberry).
Ignore any input that isn’t a fruit.
"""

fruit = input("Enter a fruit: ")
calories = {
    'Apple':130,
    'Avocado':50,
    'Banana':110,
    'Cantaloup':50,
    'Grapefruit':60,
    'Grapes':90,
    'Honeydew Melon':50,
    'Kiwifruit':90,
    'Lemon':15,
    'Lime':20,
    'Nectarine':60,
    'Orange':80,
    'Peach':60,
    'Pear':100,
    'Pineapple':50,
    'Plums':70,
    'Strawberries':50,
    'Sweet Cherries':100,
    'Tangerine':50,
    'Watermelon':80
    }

if fruit in calories:
    print("Calories: ", calories[fruit])