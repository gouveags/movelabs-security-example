from fastapi import APIRouter, Depends, HTTPException, status

from movelabs_security_example.core.dependencies import get_current_user
from movelabs_security_example.db import db
from movelabs_security_example.models.study_resource import (
    ResourceLevel,
    StudyPath,
    StudyResource,
)

router = APIRouter(
    prefix="/study-resources",
    tags=["study-resources"],
    dependencies=[Depends(get_current_user)],
)


@router.get("/", response_model=StudyPath)
def get_all_resources():
    resources = db.get_all_study_resources()
    return StudyPath(resources=resources, total_resources=len(resources))


@router.get("/by-level/{level}", response_model=StudyPath)
def get_resources_by_level(level: ResourceLevel):
    all_resources = db.get_all_study_resources()
    filtered = [r for r in all_resources if r.level == level]
    return StudyPath(resources=filtered, total_resources=len(filtered))


@router.get("/{resource_id}", response_model=StudyResource)
def get_resource(resource_id: int):
    resource = db.get_study_resource(resource_id)

    if resource is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Resource with id {resource_id} not found",
        )

    return resource
