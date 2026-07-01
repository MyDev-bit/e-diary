from fastapi import APIRouter, Depends, Query

from src.api.dependens import admin_checker

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("/")
async def get_all_schools() -> None:
    pass


@router.get("/{school_id}")
async def get_all_schools_by_id(school_id: str) -> None:
    pass


@router.post("/", dependencies=[Depends(admin_checker)])
async def create_school() -> None:
    pass


@router.delete("/{school_id}")
async def delete_school_by_id(school_id: str) -> None:
    pass


@router.patch("/{school_id}")
async def path_info_of_school(school_id: str) -> None:
    pass


@router.put("/{school_id}")
async def put_school(school_id: str) -> None:
    pass


@router.post("/ads")
async def create_add() -> None:
    pass


@router.get("/ads/all")
async def get_all_ads() -> None:
    pass


@router.delete("/ads/{ad_id}")
async def delete_ad_by_id(ad_id: str) -> None:
    pass


@router.patch("/ads/{ad_id}")
async def edit_ad_by_id(ad_id: str) -> None:
    pass


@router.put("/ads/{ad_id}")
async def edit_ad_by_id(ad_id: str) -> None:
    pass


@router.delete("/{school_id}/users/{user_id}")
async def kick_user_into_school(school_id: str, user_id: str) -> None:
    pass


@router.get("/{school_id}/users/")
async def get_users_of_school(school_id: str, status: str = Query()) -> None:
    pass


@router.get("/{school_id}/users/all")
async def get_all_users_in_class(school_id: str) -> None:
    pass


@router.put("/{school_id}/users/transfer")
async def edit_ad_by_id(school_id: str) -> None:
    pass


@router.post("/{school_id}/staff/")
async def add_staff_to_school(school_id: str) -> None:
    pass


@router.delete("/{school_id}/staff/{staff_id}")
async def kick_staff_to_school(school_id: str, staff_id: str) -> None:
    pass


@router.get("/{school_id}/staff/all")
async def get_all_staff(school_id: str) -> None:
    pass


@router.get("/{school_id}/staff/{staff_id}")
async def get_staff_by_id(school_id: str, staff_id: str) -> None:
    pass
