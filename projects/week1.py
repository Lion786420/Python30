movies = [
    ("Eternal Sunshine of the Spotless Mind", 20000000),
    ("Memento", 9000000),
    ("Requiem for a Dream", 4500000),
    ("Pirates of the Caribbean: On Stranger Tides", 379000000),
    ("Avengers: Age of Ultron", 365000000),
    ("Avengers: Endgame", 356000000),
    ("Incredibles 2", 200000000)
]
total_budget=0

for movie in movies:
    total_budget+=movie[1]
average_budget=total_budget/len(movies)
print(f"Average Budget of the movies: {total_budget/len(movies)}")
more_than_average=0

for movie in movies:
    if movie[1]>average_budget:
        print(f"{movie[0]} has budget higher than average budget by {movie[1]-average_budget}")
        more_than_average+=1
print(f"{more_than_average} movies spent more than average budget")