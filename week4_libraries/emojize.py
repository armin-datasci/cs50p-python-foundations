"""
prompts the user for a str in English
outputs the “emojized” version of that str, converting any codes (or aliases) therein to their corresponding emoji.

the url address of the library used in this program:
"https://carpedm20.github.io/emoji/all.html?enableList=enable_list_alias"
"""

import emoji # type: ignore

## Get a sense of what emoji package contains
# import random
# samples = dict(random.sample(sorted(emoji.EMOJI_DATA.items()), 10))
# for sample in samples.items():
#     print(sample)

# Test cases: :1st_place_medal: | :thumbs_up: | :money_bag:
# Enter one of the test cases at the prompt: 
emoji_name = input("input: ")
print(emoji.emojize(emoji_name))