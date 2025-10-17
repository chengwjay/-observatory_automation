import requests
import logging
from utils.utils import get_the_day_after_tomorrow

url = "https://pda.weather.gov.hk/locspc/data/fnd_e.xml"


def test_get_the_day_after_tomorrow_humidity():
    response = requests.get(url)
    assert response.status_code == requests.codes.ok
    forecast_detail = response.json()['forecast_detail']
    assert len(forecast_detail) == 9
    for i in range(len(forecast_detail)):
        assert forecast_detail[i]['max_rh']
        assert forecast_detail[i]['min_rh']
    for each_detail in forecast_detail:
        if each_detail['forecast_day_of_week'] == get_the_day_after_tomorrow():
            logging.info(str(each_detail['min_rh']) + str(each_detail['max_rh']))
            print(str(each_detail['min_rh']) + str(each_detail['max_rh']))    
    

if '__name__' == '__main__':
    test_get_the_day_after_tomorrow_humidity()