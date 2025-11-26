import requests
import re

BASE_URL = "https://dog.ceo/api"
IMG_RE = re.compile(r"^https://.*\.(jpg|jpeg|png|gif)$", re.IGNORECASE)

# Список всех пород
def test_list_all_breeds():
    resp = requests.get(f"{BASE_URL}/breeds/list/all")
    data = resp.json()
    assert resp.status_code == 200
    assert isinstance(data["message"], dict)
    assert len(data["message"]) > 0

# Случайное изображение любой породы
def test_random_image():
    resp = requests.get(f"{BASE_URL}/breeds/image/random")
    data = resp.json()
    assert resp.status_code == 200
    assert IMG_RE.match(data["message"])
    assert data["status"] == "success"

# Несколько случайных изображений
def test_random_images_n():
    n = 3
    resp = requests.get(f"{BASE_URL}/breeds/image/random/{n}")
    data = resp.json()
    assert resp.status_code == 200
    assert isinstance(data["message"], list)
    assert len(data["message"]) == n
    for url in data["message"]:
        assert IMG_RE.match(url)

# Все изображения конкретной породы
def test_breed_images():
    breed = "bulldog"
    resp = requests.get(f"{BASE_URL}/breed/{breed}/images")
    data = resp.json()
    assert resp.status_code == 200
    assert isinstance(data["message"], list)
    assert len(data["message"]) > 0
    for url in data["message"]:
        assert IMG_RE.match(url)

# Случайное изображение конкретной породы
def test_breed_random_image():
    breed = "bulldog"
    resp = requests.get(f"{BASE_URL}/breed/{breed}/images/random")
    data = resp.json()
    assert resp.status_code == 200
    assert IMG_RE.match(data["message"])
    assert data["status"] == "success"
