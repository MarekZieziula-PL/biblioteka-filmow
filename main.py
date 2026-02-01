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
