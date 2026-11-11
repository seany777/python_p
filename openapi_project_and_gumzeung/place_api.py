import os
import requests
from dotenv import load_dotenv

load_dotenv()
KAKAO_API_KEY = os.getenv("KAKAO_API_KEY")


def get_maploc(x_num, y_num):
    try:
        url = "https://dapi.kakao.com/v2/local/geo/coord2regioncode.json"
        headers = {"Authorization": "KakaoAK " + KAKAO_API_KEY}
        params = {"x": x_num, "y": y_num}
        response = requests.get(url, headers=headers, params=params, timeout=10)
        data = response.json()

        return data
    except:
        print("네트워크 확인하세요")


def search_by_cate(x_num, y_num, category):
    try:
        url = "https://dapi.kakao.com/v2/local/search/category.json"
        headers = {"Authorization": "KakaoAK " + KAKAO_API_KEY}
        params = {
            "x": x_num,
            "y": y_num,
            "radius": 600,
            "size": 5,
            "category_group_code": category,
        }
        response = requests.get(url, headers=headers, params=params, timeout=10)
        data = response.json()
        return data
    except:
        print("네트워크를 확인하세요")


def get_rest_api_data():
    try:
        url = "https://rest-api-test-self.vercel.app/api/5"
        response = requests.get(url)
        data = response.json()
        a=[]
        for i in range(0,5,1):
            a.append([data["completed"][i]["id"],data["completed"][i]["title"],data["completed"][i]["priority"],data["completed"][i]["due"]["date"],data["completed"][i]["assignee"]["name"]])
        return a    
    except:
        print("네트워크 확인하세요")
#id, title, prio, due/date, assignee/name
