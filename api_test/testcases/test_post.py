import pytest
import yaml
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@pytest.fixture(scope="module")
def post_data():
    with open(DATA_DIR / "posts.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def test_get(client):
    resp = client.get("/posts/1")
    assert resp.status_code == 200
    assert resp.json()["id"] == 1


def test_create_post(client, post_data):
    payload = post_data["create_post"]
    resp = client.post("/posts", json=payload)
    assert resp.status_code == 201
    assert resp.json()["title"] == payload["title"]


@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_post_param(client, post_id):
    resp = client.get(f"/posts/{post_id}")
    assert resp.status_code == 200
    assert resp.json()["id"] == post_id

def test_update_post(client):
    """PUT：更新一条数据"""
    payload = {"id": 1, "title": "更新后的标题", "body": "更新后的内容", "userId": 1}
    resp = client.put("/posts/1", json=payload)
    assert resp.status_code == 200
    assert resp.json()["title"] == payload["title"]


def test_delete_post(client):
    """DELETE：删除一条数据"""
    resp = client.delete("/posts/1")
    assert resp.status_code == 200
