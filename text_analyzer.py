def count_items(my_list):  # to count the number of items in a list
    """
    Return the number of elements in *my_list*.
    """
    return len(my_list)

try:
    sentance = input("Enter a sentance: ")
    clean_sentance = sentance.strip(",*-.@#^%$()=+!;:<>?/") # for cleaning the sentance form any unwanted characters
    sentance = clean_sentance.replace(" ","_") # changing the space to underscor for better manipulation of the sentance
    words = sentance.split("_") # spliting the sentance into words and storing it in a list

    first_word = words[0] # getting the first word of the sentance with the help of list
    last_word = words[-1] # getting the last word of the sentance with the help of list

    # counting everything in the sentence here
    spaces = sentance.count("_") 
    count_words =  count_items(words)
    count_characters = len(sentance)

    print(f"first word: {first_word.capitalize()}\n, last word: {last_word}\n, number of words: {count_words}\n, number of characters: {count_characters}\n, number of spaces: {spaces}\n")
except IndexError as e:
    print(f"Error: {e}. please enter a valid sentace with at least one word.")