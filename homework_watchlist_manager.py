watchlist = []

while True:
    print('\n1. Afzoodan film')
    print('2. Hazf film')
    print('3. Moratab sazi alefbaei')
    print('4. Namayesh list')
    print('5. Khoroj')
    choice = input('Entekhab shoma: ')

    if choice == '1':
        name = input('Nam film: ')
        year = int(input('Sal sakht: '))
        rating = float(input('Emtiaz: '))
        movie = (name, year, rating)
        watchlist.append(movie)
        print('Film ezafe shod.')
    elif choice == '2':
        remove_name = input('Nam film baraye hazf: ')
        for i in range(len(watchlist)):
            if watchlist[i][0] == remove_name:
                watchlist.pop(i)
                print('Film hazf shod.')
                break
        else:
            print('Film peyda nashod.')
    elif choice == '3':
        watchlist.sort()
        print('List moratab shod.')
    elif choice == '4':
        if len(watchlist) == 0:
            print('List khali ast.')
        else:
            for i in range(len(watchlist)):
                movie = watchlist[i]
                print(f'{i + 1}. {movie[0]} ({movie[1]}) - Emtiaz: {movie[2]}')
    elif choice == '5':
        break
    else:
        print('Gozine namotabar ast.')
