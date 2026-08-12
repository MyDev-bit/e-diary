from uuid import uuid7

from src.modules.users.dto import UserProfileDTO, UserProfileEditDTO


async def test_get_user_by_id(account) -> None:
    response = await account.ac.get(f"/users/{account.response_register.user_id}")
    assert response.status_code == 200
    assert isinstance(response.json(),dict)
    response_schema = UserProfileDTO(**response.json())
    assert response_schema.user_name == account.response_register.user_name
    assert response_schema.user_status == "no_register"

async def test_edit_profile(account) -> None:
    new_user_name = f"u_{uuid7()}"
    edit_model = UserProfileEditDTO(old_user_name=account.response_register.user_name,
                                    new_user_name=new_user_name,
                                    user_password="password")
    response = await account.ac.put("/users/",json=edit_model.model_dump())
    assert response.status_code != 403
    assert response.status_code == 200
    response_model = UserProfileDTO(**response.json())
    assert response_model.user_name == new_user_name


async def test_logout(account) -> None:
    response = await account.ac.post("/users/me/logout")
    assert response
    assert response.status_code == 200
    assert isinstance(response.json(),dict)
    assert response.json()["message"]
    assert response.json()["message"] == "Вы вышли с аккаунта"

async def test_get_all(account) -> None:
    response = await account.ac.get("/users/")
    assert isinstance(response.json(),list)
    assert response.status_code == 200

