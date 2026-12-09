# -*- coding: utf-8 -*-
"""ergasia2_Korilli_M901.ipynb



Original file is located at
    https://colab.research.google.com/drive/1ilheLqoxBwHQz1Ps5kIUvTS_2RdbanKn
"""

def text_stats(text: str) -> dict:
    """ This function returns a dictionary with the text stats."""

    def preprocess(text: str) -> str:
        """ This function pre-processes the input text string"""
        #υπαρχουν διαφοροι τροποι να το κανεις οπως πχ .sub και .translate, αλλα ειναι λιγο advanced για αυτη την εργασια
        #μπορουσα επισης να κανω .replace().replace()...endlessly αλλα αυτο δεν ειναι ιδιαιτερα βοηθητικο οποτε εφτιαξα for loop
        text= text.lower()
        for character in "#,.-?!:;\";`'()«»":
            text= text.replace(character, " ")
        return text

    def get_character_count(text: str) -> int:
        """ This function returns the character count of the text input string"""
        return len(text)

    def get_word_list(prep_text: str) -> list:
        """ This function returns a list of all whitespace separated words."""
        return prep_text.split()

    def get_word_count(prep_text: str, word_list: list)-> int:
        """ This function returns the word count of the preprocessed string, counting as words anything separated by white spaces"""
        return len(word_list)

    def get_vowels_count(prep_text: str)-> int:
        vowel_count = 0
        for vowel in "αεηιουωάέήίόύώϊϋΐΰaeiou":
            vowel_count= vowel_count + prep_text.count(vowel)
        return vowel_count

    def get_unique_word_count(word_list: list)-> int:
        """ This function returns the number of unique words."""
        word_set = set(word_list)
        return len(word_set)

    def get_longest_word(word_list: list)-> str: #Δεν με νοιαζει να βαλω το word set επειδη και το list εχει τις ιδιες λεξεις απλα διπλες....
        """ This function returns the longest word."""
        current_max_len= 0
        current_max_len_word= ""
        for current_word in word_list:
            current_len= len(current_word)
            if current_max_len < current_len:
                current_max_len= current_len
                current_max_len_word= current_word
        return current_max_len_word

    def get_average_word_length(word_list: list)-> float:
        """ This function returns the average word length of the input text."""
        total_len= 0
        for word in word_list:
            total_len= total_len + len(word)
        avg_len= float(total_len) / float(len(word_list)) #αν δεν εκανα αυτα τα 2 cast σε float, θα εβγαζε απλα integer.
        return avg_len

    #Δεν δινει το character count του preprocessed, αλλα του input text
    prep_text= preprocess(text)
    word_list= get_word_list(prep_text)

    character_count= get_character_count(text)
    word_count= get_word_count(prep_text, word_list)
    vowels_count= get_vowels_count(prep_text)
    unique_word_count = get_unique_word_count(word_list)
    average_word_length= get_average_word_length(word_list)
    max_len_word = get_longest_word(word_list)

    return {
        "Word count": word_count,
        "Character count": character_count,
        "Vowel count": vowels_count,
        "Unique word count": unique_word_count,
        "Longest word": max_len_word,
        "Average word length": average_word_length
     }

from pprint import pprint

user_in = input()

import sympy as sp
#greek txt for user in: "Σε πρόσφατο άρθρο του με τίτλο «Η Ευρώπη πρέπει να συνομιλήσει με τη Ρωσία», ο σερ Σάιμον Γκας, πρώην πρόεδρος της Μεικτής Επιτροπής Πληροφοριών της Βρετανίας και πρώην πρεσβευτής της χώρας στην Αθήνα και την Τεχεράνη, υποστήριζε ότι η Ευρώπη οφείλει να αποκαταστήσει τους διαύλους επικοινωνίας με τη Μόσχα και να έχει τη δική της θέση στο τραπέζι των διαπραγματεύσεων."

#english txt for user in: "It’s time to pass the torch,”Mr. Schumer said in a 30-minute interview in his Capitol office, where he described an aggressive plan to lay the foundation for a Democratic presidency and an expanded Senate majority.“But you don’t pass the torch by just throwing it and saying, ‘Here it is. You take over.’ I’ve had a lot of experience. Hopefully, I’ve gained a lot of wisdom. And I want to share that with my colleagues- the new ones particularly, but the older ones too.”

str_stats = text_stats(user_in)
pprint(str_stats) #μαθαμε το pretty print στα μαθηματικα στην γραμμικη αλγεβρα επειδη επρεπε να κανουμε pretty print τα ημιτονα κλπ του θ