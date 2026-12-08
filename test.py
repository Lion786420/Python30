movie_list=[("Shawshank",1986)]
movie_name=input("Enter new movie name: ")
movie_release=input("Enter movie release year: ")
new_movie=(movie_name,movie_release)
movie_list.append(new_movie)
print(movie_list)
remove=int(input("Which index do u wanna remove: "))
print(movie_list.pop(remove))