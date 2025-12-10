from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.course import Course
from app.schemas.courses import CourseCreate, CourseRead, CourseUpdate

router = APIRouter(prefix="/courses", tags=["courses"])


@router.get("/", response_model=list[CourseRead])
def get_all(
    db: Session = Depends(get_db),
) -> list[CourseRead]:
    return db.query(Course).all()


@router.post("/", response_model=CourseRead)
def create(
    payload: CourseCreate,
    db: Session = Depends(get_db),
) -> CourserRead:
    course = Course(
        title=payload.title,
        description=payload.description,
    )

    db.add(course)
    db.commit()
    db.refresh(course)

    return course


@router.get("/{id}", response_model=UserRead)
def get_by_id(
    id: int,
    db: Session = Depends(get_db),
) -> UserRead:
    user = db.query(User).get(id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.patch("/{id}", response_model=UserRead)
def update(
    id: int,
    payload: UserUpdate,
    db: Session = Depends(get_db),
) -> UserRead:
    user = db.query(User).get(id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)

    return user


@router.delete("/{id}")
def delete(
    id: int,
    db: Session = Depends(get_db),
) -> dict:
    user = db.query(User).get(id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()

    return {"detail": "User deleted"}
