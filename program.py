import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

df = pd.read_csv('data/netflix_titles.csv')
df.drop_duplicates(inplace=True)
df['date_added'].dropna(axis=0,inplace=True)
df['rating'].fillna('not rated',inplace=True)
df.fillna('unknown',inplace=True)
df.to_csv("data/cleaned_data.csv",index=False)

# 1.what is the persentage of movies vs tv shows on netflix?
plt.figure(figsize=(6,6))
count_type = df['type'].value_counts()
plt.pie(count_type,labels=count_type.index,colors=['#119822','#73BA9B'],autopct='%1.1f%%',startangle=90)
plt.title('Movies & TV Shows persentage')
plt.tight_layout()
plt.savefig('visualizations/movie_&_tvShow_percentage.png',dpi = 150)
plt.show()

# 2.which contry produces the most content(top 5)?
plt.figure(figsize=(8,6))
country_count = df[df['country'] != 'unknown']['country'].value_counts().head(5)
colors=['#5BC0EB','#FDE74C','#9BC53D','#C3423F','#404E4D']
plt.bar(country_count.index,country_count.values,color=colors)
plt.title("Top 5 most content produced countries")
plt.xlabel("countries")
plt.ylabel("values")
plt.tight_layout()
plt.savefig('visualizations/top_5_countries(content).png',dpi = 150)
plt.show()

# 3.what are top 5 genres/categories?
listedin_count = df['listed_in'].str.split(',').explode().str.strip().value_counts().head(5)
plt.figure(figsize=(10,6))
colors=['#271F30','#6C5A49','#C8AD55','#D0FCB3','#9BC59D']
plt.barh(listedin_count.index,listedin_count.values,color=colors)
plt.title("Top 5 genres/categories")
plt.xlabel("categories")
plt.ylabel("values")
plt.tight_layout()
plt.savefig('visualizations/top_5_categories.png',dpi = 150)
plt.show()

# 4.how has number of movies/tv shows changed per year?
year_count = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(12,6))
plt.plot(year_count.index,year_count.values,color='blue',label='number of movie/shows released')
plt.title("Number of movies/tv shows changed per year")
plt.xlabel("years")
plt.ylabel("count")
plt.legend()
plt.tight_layout()
plt.savefig('visualizations/movies&tvshows_per_years.png',dpi = 150)
plt.show()

# 5.What is the top 10 rating distribution of movies/tvshows
rating_count = df['rating'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.bar(rating_count.index,rating_count.values,color='blue')
plt.title(" Top 10 rating distributions")
plt.xlabel("ratings")
plt.ylabel("values")
plt.tight_layout()
plt.savefig('visualizations/ratings.png',dpi = 150)
plt.show()

# 6.are movies getting shorter or longer over time?
movies_df = df[df['type'] == 'Movie'].copy()
movies_df = movies_df[movies_df['duration'].str.contains('min',na=False)]
movies_df['duration'] = movies_df['duration'].str.replace('min','').astype(float)
plt.figure(figsize=(10,6))
plt.scatter(movies_df['release_year'],movies_df['duration'],alpha=0.4)
plt.title("movies getting shorter or longer over time")
plt.xlabel(" release years")
plt.ylabel("movie duration(minutes)")
plt.tight_layout()
plt.savefig('visualizations/durations.png',dpi = 150)
plt.show()

# 7.Which actors appear most frequently on netflix?
cast_df = df[df['cast'] != 'unknown']['cast']
cast_count = cast_df.str.split(',').explode().str.strip().value_counts().head(10)
plt.figure(figsize=(12,6))
colors = ["#605B56","#837A75","#ACC18A","#DAFEB7","#F2FBE0","#605B56","#837A75","#ACC18A","#DAFEB7","#F2FBE0"]
plt.bar(cast_count.index,cast_count.values,color=colors)
plt.title("actors appear most frequently on netflix")
plt.xlabel("actors name")
plt.ylabel("value of times they appear")
plt.tight_layout()
plt.savefig('visualizations/frequently_appering_actors.png',dpi = 150)
plt.show()

# 8.adding multiple-plots(4) in one figure.
fig, ax = plt.subplots(2,2,figsize=(10,5))
fig.suptitle('Overview of netflix dataset')

count_type = df['type'].value_counts()

count_year = df['release_year'].value_counts().sort_index()

movies_clm = df[df['type']== 'Movie'].copy()
movies_clm = movies_clm[movies_clm['duration'].str.contains('min',na=False)]
movies_clm['duration'] = movies_clm['duration'].str.replace('min','').astype(float)

rating_df = df['rating'].value_counts().head(10)

ax[0,0].bar(count_type.index,count_type.values,color='skyblue')
ax[0,0].set_title("Movies & TV Shows persentage")
ax[0,0].set_ylabel('number of Movies & TV Shows')

ax[0,1].plot(count_year.index,count_year.values,color='blue',label='number of movie/shows released')
ax[0,1].set_title('releases per year')
ax[0,1].set_ylabel('count')
ax[0,1].get_legend()

ax[1,0].hist(movies_clm['duration'],bins=20,color='orange',edgecolor='black')
ax[1,0].set_title('distribution of movie duration')
ax[1,0].set_xlabel('duration(minuts)')
ax[1,0].set_ylabel('count')

ax[1,1].bar(rating_df.index,rating_df.values,color='blue')
ax[1,1].set_title('top 10 rating distribution of movies/tvshows')
ax[1,1].set_xlabel('rating type')
ax[1,1].set_ylabel('count')

plt.tight_layout()
plt.savefig('visualizations/Overview.png',dpi=150)
plt.show()