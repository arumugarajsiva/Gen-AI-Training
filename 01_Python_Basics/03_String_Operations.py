story = """On a hot day, a thirsty crow found a pitcher with little water. 
He dropped pebbles inside until the water rose, 
and happily drank his fill before flying away home."""

print(f"length of the story: {len(story)}")
print(f"the word crow appears {story.find('crow')} @character position")

story = story.replace("crow", "sparrow")
print(story)

#convert string to lowercase
print(story.lower())

#convert string to uppercase
print(story.upper())

#split the string into a list of words
words = story.split()

for word in words:
    print(word)

#check if the string starts with "On"
print(story.startswith("On"))
