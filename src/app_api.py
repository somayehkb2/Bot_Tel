import requests

def get_movie_info_by_id(movie_id):
    try:
        url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            return 'ERROR'
        data = response.json()
        return {
            'id': data.get('id'),
            'title': data.get('title'),
            'year': data.get('year'),
            'country': data.get('country'),
            'director': data.get('director'),
            'imdb': data.get('imdb_rating'),
        }
    except Exception as e:
        print(f'API Error (by_id): {e}')
        return 'ERROR'


def get_search_movies(movie_name):
    """جستجو بر اساس اسم - لیست فیلم‌ها رو برمی‌گردونه"""
    try:
        url = 'https://moviesapi.ir/api/v1/movies'
        params = {'q': movie_name}
        response = requests.get(url, params=params, timeout=10)
        if response.status_code != 200:
            return 'ERROR'
        data = response.json()
        results = data.get('data', [])
        movies = []
        for item in results[:5]:  # فقط ۵ نتیجه اول
            movies.append({
                'id': item.get('id'),
                'title': item.get('title'),
                'year': item.get('year'),
                'country': item.get('country'),
                'imdb': item.get('imdb_rating')
            })
        return movies
    except Exception as e:
        print(f'API Error (search): {e}')
        return 'ERROR'




if __name__ == '__main__':
    # id =  input('Enter Your movie id: ')
    # result = get_movie_info_by_id(id)
    # print(f'result is: {result}')
    movie_name = input('enter movie name: ')
    result = get_search_movies(movie_name)
    print(f'result: {result}')