from src.services.auth import AuthService


async def test_auth_service(db) -> None:
    auth = AuthService(db)
    hash = await auth.hash_password("password")
    assert hash

    verify = await auth.verify_password("password",hash)
    assert verify
    assert verify is True
    assert verify is False
