#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd


# In[2]:


movies = pd.read_csv("movies.csv")


# In[3]:


movies


# In[4]:


#Cleaning the titles 
# the re is actuly the python regular experssion library 
# Actulay the regular experssion do is remove the other stuff not in regular experssion


# In[5]:


import re
def clean_title(title):
    return re.sub("[^a-zA-Z0-9 ]","",title)


# In[6]:


# use pandas apply method to apply the function which we make


# In[7]:


movies["clean_title"]=movies["title"].apply(clean_title)


# In[8]:


movies


# In[9]:


# here I bascialy do is import the library of Sklearn, which basically text to the number 
# That's mean the convert the word in sort of numbers
# the ngram_range do here make the pair like how much the number of words converted into the numbers(digits)
# After data we convert our titles into the matrix or sets of numbers


# In[9]:


from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(ngram_range =(1,2))

tfidf = vectorizer.fit_transform(movies["clean_title"])


# In[11]:


# In here basacily develop a search engin where search title and based on simlarity score search movies and show the list
# the cosine_similarity methode word on the princeple of score of query adn the matrix we make
# argpartition do here simply the similar result 
# indices the index 


# In[10]:


from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def search(title):
    title = clean_title(title)
    query_vec = vectorizer.transform([title])
    similarity = cosine_similarity(query_vec,tfidf).flatten()
    indices = np.argpartition(similarity,-10)[-10:]
    results = movies.iloc[indices][::-1]
    return results



# In[13]:


# In there simply i do is make an widget usnig the python laibrary ipywidgets
# Nothing the rocket science there simply passess the values to widgets and get results from the widgets


# In[11]:


import ipywidgets as widgets
from IPython.display import display

#movie_input = widgets.Text(
 #   value =" ",
  #  description ="Movie Title",
   # disabled =False
#)

#movie_list = widgets.Output()

#def on_type(data):
 #   with movie_list:
  #      movie_list.clear_output()
   #     title=data["new"]
    #    if len(title) >5:
     #       display(search(title))
#movie_input.observe(on_type, names="value")
#display(movie_input,movie_list)


# In[12]:


ratings= pd.read_csv("ratings.csv")


# In[13]:


ratings


# In[17]:


#movie_id = 2153


# In[18]:


#similar_users = ratings[(ratings["movieId"] == movie_id)  & (ratings["rating"] >= 4)]["userId"].unique()


# In[ ]:


#similar_users


# In[ ]:


#similar_user_rec = ratings[(ratings["userId"].isin(similar_users))  & (ratings["rating"] >= 4)]["movieId"]
#similar_user_rec= similar_user_rec.value_counts()/len(similar_users)
#similar_user_rec = similar_user_rec[similar_user_rec > .1]


# In[ ]:


#similar_user_rec


# In[ ]:


#all_users = ratings[(ratings["movieId"].isin(similar_user_rec.index)) & (ratings["rating"] > 4)]


# In[ ]:


#all_users_rec = all_users["movieId"].value_counts() / len(all_users["userId"].unique())


# In[ ]:


#all_users_rec


# In[ ]:


#rec_percentages = pd.concat([similar_user_rec,all_users_rec], axis =1 )
#rec_percentages.columns = ["Similar" , "all"]


# In[ ]:


#rec_percentages


# In[ ]:


#rec_percentages["Score"] = rec_percentages["Similar"] / rec_percentages["all"]


# In[ ]:


#rec_percentages = rec_percentages.sort_values("Score", ascending=False)


# In[ ]:


#rec_percentages


# In[ ]:


#rec_percentages.head(10).merge(movies, left_index=True,right_on="movieId")


# In[14]:


def find_similar_movies(movie_id):
    similar_users = ratings[(ratings["movieId"] == movie_id)  & (ratings["rating"] >= 4)]["userId"].unique()
    similar_user_rec = ratings[(ratings["userId"].isin(similar_users))  & (ratings["rating"] >= 4)]["movieId"]
    
    similar_user_rec= similar_user_rec.value_counts()/len(similar_users)        
    similar_user_rec = similar_user_rec[similar_user_rec > .10]

    all_users = ratings[(ratings["movieId"].isin(similar_user_rec.index)) & (ratings["rating"] > 4)]
    all_users_rec = all_users["movieId"].value_counts() / len(all_users["userId"].unique())
   
    rec_percentages = pd.concat([similar_user_rec,all_users_rec], axis =1 )
    rec_percentages.columns = ["Similar" , "all"]

    rec_percentages["Score"] = rec_percentages["Similar"] / rec_percentages["all"]
    rec_percentages = rec_percentages.sort_values("Score", ascending=False)
    return rec_percentages.head(10).merge(movies, left_index=True,right_on="movieId")[["Score","title","genres"]]


# In[15]:


movie_input_name = widgets.Text(
    value ="Toy Story",
    description ="Movie Title",
    disabled =False
)

recommendation_list = widgets.Output()

def on_type(data):
    with recommendation_list:
        recommendation_list.clear_output()
        title=data["new"]
        if len(title) >4:
            results= search(title)
            movie_id = results.iloc[0]["movieId"]
            display(find_similar_movies(movie_id))
movie_input_name.observe(on_type, names="value")
display(movie_input_name,recommendation_list)


# In[ ]:




