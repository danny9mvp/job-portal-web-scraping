from unittest.mock import MagicMock, patch

import scraping.site_scraping as site_scraping

from tests.conftest import load_mock_dict

URL = 'https://www.buscadordeempleo.gov.co/backbue/v1//vacantes/resultados?'

def test_get_url(load_mock_dict):
    # Act
    with patch('requests.get') as get_url_mock:
        # Arrange
        query_params = load_mock_dict("query_params.json")
        headers = load_mock_dict("headers.json")
        response = load_mock_dict("vacantes_response.json")
        response_mock = MagicMock()
        response_mock.json.return_value = response
        response_mock.status_code = 200
        get_url_mock.return_value = response_mock

        # Act
        get_url_response = site_scraping.get_url(URL, query_params, headers)

        # Assert
        assert get_url_response["resultados"] is not None
        assert get_url_response["resultados"][0]["CODIGO_VACANTE"] == "1626436242-68"
        assert get_url_response["totalPages"] == 1