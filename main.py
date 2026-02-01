import random

catalog=[]

class movie():
    def __init__(self,title,release_year,genre,plays):
        self.title=title
        self.release_year=release_year
        self.genre=genre
        self.plays=plays

    def play(self):
        self.plays+=1

    def __str__(self):
        return f'{self.title} ({self.release_year})'
    

class series(movie):
    def __init__(self,episode,season,*args,**kwargs):
        super().__init__(*args, **kwargs)
        self.episode=episode
        self.season=season

    def play(self):
        self.plays+=1

    def __str__(self):
        return f"{self.title} S{self.season:02d}E{self.episode:02d}"
    

def get_movies(objects=catalog, cls=movie, cls2=series):
    movies=[]
    for i in objects:
        if isinstance(i,cls) and not isinstance(i,cls2):
            movies.append(i)
    return movies.sort()

def get_series(objects=catalog, cls=series):
    series=[]
    for i in objects:
        if isinstance(i,cls):
            series.append(i)
    return series.sort()

def search(title,objects=catalog):
    for i in objects:
        if i.title==title:
            return i
        
def generate_views():
    object=random.choice(catalog)
    number=random.randint(1,100)
    object.plays+=number

def generate_views_x_10():
    for i in range(10):
        generate_views()

def top_titles(objects, n):
    sorted_objects = sorted(objects, key=lambda x: x.plays, reverse=True)
    return sorted_objects[:n]
