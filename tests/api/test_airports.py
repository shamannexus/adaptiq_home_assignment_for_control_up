import pytest
import requests
import constants as cc


@pytest.mark.api
def test_airport_count_is_30(airport_gap_base_url):
    r = requests.get(f'{airport_gap_base_url}/{cc.airports_path}')
    assert r.status_code == 200, f"Unexpected status code: {r.status_code}"
    data = r.json().get('data', [])
    assert len(data) == 30, f"Expected 30 airports, got {len(data)}"


@pytest.mark.api
def test_airports_include_specific_names(airport_gap_base_url):
    r = requests.get(f'{airport_gap_base_url}/{cc.airports_path}')
    assert r.status_code == 200, f"Unexpected status code: {r.status_code}"
    data = r.json().get('data', [])
    names = {a['attributes']['name'] for a in data}
    expected = {'Akureyri Airport', 'St. Anthony Airport', 'CFB Bagotville'}

    missing = expected - names
    assert not missing, f"Missing airports from response: {missing}"


@pytest.mark.api
def test_distance_between_kix_and_nrt_gt_400_km(airport_gap_base_url):
    r = requests.post(
        f'{airport_gap_base_url}/{cc.airports_path}/{cc.airports_distance}',
        json={'from': 'KIX', 'to': 'NRT'}
    )
    assert r.status_code == 200, f"Unexpected status code: {r.status_code}"
    km = r.json()['data']['attributes']['kilometers']
    print("KM", km)
    assert float(km) > 400, f"Expected distance > 400 km, got {km}"
