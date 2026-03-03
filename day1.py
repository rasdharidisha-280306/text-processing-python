# # #Write Python functions to tokenize text, count word frequency, and remove stopwords from a paragraph.
import string
text = "Hello!!! everyone. how are you?????? Are you feeling well today? how was your day?"
def tokenize(s) :
     translator = str.maketrans("" , "", string.punctuation)
     s = s.lower()
     clean_text= text.translate(translator)
     # tokenize
     tokens = clean_text.split()
     return tokens
result = tokenize(text)
print( result)
def compute_word_frequency(word_list) :   #count word occurencies
     frequency = {}
     for word in word_list :
          if word in frequency :
               frequency[word] += 1
          else :
               frequency[word] = 1
     return frequency
stopwords = {"is" , "and", "to", "the", "a", "of", "in"}
def remove_stopwords(word_list , stopwords) :  #remove stopwords
     filtered_words = []
     for word in word_list :
          if word not in stopwords :
               filtered_words.append(word)
     return filtered_words

tokens = tokenize(text)
filtered_tokens = remove_stopwords(tokens , stopwords)
frequency_of_words = compute_word_frequency(filtered_tokens)

print(tokens)
print(filtered_tokens)
print(frequency_of_words)
