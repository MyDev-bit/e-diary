async def test_get_all_classes(account) -> None:
    response = await account.ac.get("/classes/")
    assert response
    assert response.status_code == 200
    assert isinstance(response.json(),list)
    assert not isinstance(response.json(),dict)

async def test_class_by_id(account) -> None:
    response = await account.ac.get("/classes/1")
    assert response.status_code == 404
    assert response.status_code != 200
    assert response.json()["message"] == "Запрашиваемые данные не найдены"

