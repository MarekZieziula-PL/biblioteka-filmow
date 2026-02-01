class movie():
    def __init__(self,title,release_year,genre,plays):
        self.title=title
        self.release_year=release_year
        self.genre=genre
        self.plays=plays





class series(movie):
    def __init__(self,episode,season,*args,**kwargs):
        super().__init__(*args, **kwargs)
        self.episode=episode
        self.season=season


