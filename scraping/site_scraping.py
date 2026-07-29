from random import randint
import requests

import bs4

DEFAULT_SALARY_RANGE = "$6.000.001 - $8.000.000".encode('utf-8')

SALARY_RANGES = {
    0: "$8.000.001 - $10.000.000".encode('utf-8'),
    1: "$10.000.001 - $12.000.000".encode('utf-8'),
    2: "$12.000.001 - $14.000.000".encode('utf-8')
}

USER_AGENTS = {
    0: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    1: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    2: "Mozilla/5.0 (X11; Linux x86_64; rv:121.0) Gecko/20100101 Firefox/121.0",
    3: "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
}

def get_url(url, params, headers, verify = False):
    request = requests.get(url, params=params, headers=headers, verify=verify)
    return request.json()


def get_html(url):
    return requests.get(url).text


def get_soup(html):
    return bs4.BeautifulSoup(html, 'html.parser')


def get_user_agent(rand_key = 0):
    return USER_AGENTS[0]


def build_headers(user_agent):
    return {'User-Agent': user_agent}


def build_params(**kwargs):
    params = dict()

    if 'page' in kwargs:
        params['page'] = kwargs['page']

    if 'RANGO_SALARIAL' in kwargs:
        params['RANGO_SALARIAL'] = kwargs['RANGO_SALARIAL']

    if 'BUSQUEDA' in kwargs:
        params['BUSQUEDA'] = kwargs['BUSQUEDA']

    if 'TELETRABAJO' in kwargs:
        params['TELETRABAJO'] = kwargs['TELETRABAJO']

    if 'DEPARTAMENTO' in kwargs:
        params['DEPARTAMENTO'] = kwargs['DEPARTAMENTO']

    return params

def build_results(json_res):
    results = dict()
    results[json_res["currentPage"]] = json_res["resultados"]

    if json_res["totalPages"] == 0:
        return None

    if json_res["totalPages"] > 1:
        for page in range(2, json_res["totalPages"] + 1):
            params = build_params(page=page)
            res = get_url(url, params, headers)
            json_res = res.json()
            results[json_res["currentPage"]] = json_res["resultados"]

    return results


if __name__ == '__main__':
    full_results = dict()
    key = randint(0, len(USER_AGENTS) - 1)
    headers = build_headers(get_user_agent(key))
    url = 'https://www.buscadordeempleo.gov.co/backbue/v1//vacantes/resultados?'
    query_params = {
        'page': "1",
        'RANGO_SALARIAL': DEFAULT_SALARY_RANGE,
        'BUSQUEDA': "Desarrollador",
        'TELETRABAJO': "1"
    }
    response = get_url(url, query_params, headers)

    full_results[DEFAULT_SALARY_RANGE] = build_results(response)

    for key, value in SALARY_RANGES.items():
        query_params = {
            'page': "1",
            'RANGO_SALARIAL': value,
            'BUSQUEDA': "Desarrollador",
            'TELETRABAJO': "1"
        }
        response = get_url(url, query_params, headers)

        results = build_results(response)

        if results is not None:
            full_results[value] = results
